import csv
from copy import deepcopy
from pathlib import Path
from statistics import mean, stdev
from math import sqrt
from itertools import zip_longest

import numpy as np
from scipy.stats import t

import matplotlib.pyplot as plt
import main as config
from disease_spread import DiseaseSpread
from disease_states import DiseaseState
from network import Network

PROBABILITIES = (0, 0.25, 0.5, 0.75, 1)
SEEDS = tuple(range(546, 554))
RESULTS = Path(__file__).resolve().parents[1] / "results"


class RecordedSpread(DiseaseSpread):
    def introduce_disease(self):
        self.contacts = {node: [] for node in self.network.nodes}
        for edge in self.network.edges:
            self.contacts[edge.node1].append((edge.node2, edge))
            self.contacts[edge.node2].append((edge.node1, edge))
        super().introduce_disease()
        self.daily = [(0, 1, self.num_sick)]
        self.new_cases = 0

    def get_prob_of_getting_sick(self, node):
        # Sum the same edge contributions in network order, visiting only neighbors.
        return sum(self.base_transmission_probability * edge.weight
                   for neighbor, edge in self.contacts[node]
                   if self.is_infectious(node, neighbor))

    def updateState(self, node):
        susceptible = node.state == DiseaseState.SUSCEPTIBLE
        changed_edges = super().updateState(node)
        if susceptible and node.state != DiseaseState.SUSCEPTIBLE:
            self.new_cases += 1
        return changed_edges

    def update_edges(self, nodes):
        super().update_edges(nodes)
        # Called once after all nodes have been updated, before the clock advances.
        self.daily.append((self.sim_time + 1, self.new_cases, self.num_sick))
        self.new_cases = 0


def write_csv(path, header, rows):
    with path.open("w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    network = Network(config.NUM_HOUSEHOLDS, config.AVG_HOUSEHOLD_SIZE,
                      config.AVG_HOUSEHOLD_WEIGHT, config.AVG_CONNECTIONS,
                      config.AVG_COMMUNITY_WEIGHT, config.NETWORK_SEED)
    metrics = ("peak_day", "peak_new_cases", "duration_days", "total_infected")
    daily_rows = []
    peak_rows = []
    summary_rows = []
    fig, ax = plt.subplots(figsize=(10, 6))
    for probability in PROBABILITIES:
        observations = []
        curves = []
        for seed in SEEDS:
            print(f"Simulating {probability:.0%} isolation, seed {seed}...", flush=True)
            population = deepcopy(network)
            # Disease-stage durations have a separate stream from exposure decisions.
            duration_rng = np.random.default_rng([seed, 1])
            for node in population.nodes:
                node.rng = duration_rng
            run = RecordedSpread(population, probability, seed,
                                 config.MEAN_LATENT_PERIOD, config.MEAN_PRESYMPTOMATIC_PERIOD,
                                 config.MEAN_INFECTIOUS_PERIOD, config.STANDARD_DEVIATION,
                                 config.BASE_TRANSMISSION_PROBABILITY)
            daily_rows.extend((probability, seed, *row) for row in run.daily)
            peak_day, peak_count, _ = max(run.daily, key=lambda row: row[1])
            cases = [row[1] for row in run.daily]
            values = (peak_day, peak_count, run.get_total_sim_time(), sum(cases))
            observations.append(values)
            peak_rows.append((probability, seed, *values))
            curves.append(cases)

        for metric, samples in zip(metrics, zip(*observations)):
            n = len(samples)
            center = mean(samples)
            margin = t.ppf(0.975, n - 1) * stdev(samples) / sqrt(n)
            summary_rows.append((probability, metric, n, center, center - margin, center + margin))
        # After extinction a finished run contributes zero new infections.
        curve = [mean(day) for day in zip_longest(*curves, fillvalue=0)]
        ax.plot(range(len(curve)), curve, label=f"{probability:.0%}")

    RESULTS.mkdir(exist_ok=True, parents=True)
    tables = (
        ("daily_cases.csv", ("isolation_probability", "seed", "day", "new_cases", "active_cases"), daily_rows),
        ("peaks.csv", ("isolation_probability", "seed", *metrics), peak_rows),
        ("summary.csv", ("isolation_probability", "metric", "n", "mean", "ci95_lower", "ci95_upper"), summary_rows),
    )
    for name, header, rows in tables:
        write_csv(RESULTS / name, header, rows)

    for seed in SEEDS:
        folder = RESULTS / f"seed_{seed}"
        folder.mkdir(exist_ok=True)
        for name, header, rows in tables[:2]:
            write_csv(folder / name, header, (row for row in rows if row[1] == seed))
        seed_fig, seed_ax = plt.subplots(figsize=(10, 6))
        for probability in PROBABILITIES:
            points = [(day, cases) for prob, run_seed, day, cases, _ in daily_rows
                      if run_seed == seed and prob == probability]
            days, cases = zip(*points)
            line, = seed_ax.plot(days, cases, label=f"{probability:.0%}")
            peak_day, peak_count = max(points, key=lambda point: point[1])
            seed_ax.scatter(peak_day, peak_count, color=line.get_color())
        seed_ax.set(title=f"Daily new infections (seed {seed})", xlabel="Simulation day",
                    ylabel="New infections (people)", ylim=(0, None))
        seed_ax.legend(title="Isolation probability")
        seed_fig.tight_layout()
        seed_fig.savefig(folder / "spread_curves.png", dpi=180)
        plt.close(seed_fig)

    ax.set(title=f"Mean daily new infections across {len(SEEDS)} seeds",
           xlabel="Simulation day", ylabel="Mean new infections (people)", ylim=(0, None))
    ax.legend(title="Isolation probability")
    fig.tight_layout()
    fig.savefig(RESULTS / "spread_curves.png", dpi=180)
    plt.close(fig)
    print(f"Saved results to {RESULTS}")


if __name__ == "__main__":
    main()
