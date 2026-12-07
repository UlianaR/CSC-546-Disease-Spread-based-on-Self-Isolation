import csv
from copy import deepcopy
from pathlib import Path

import matplotlib.pyplot as plt
import main as config
from disease_spread import DiseaseSpread
from disease_states import DiseaseState
from network import Network

PROBABILITIES = (0, 0.25, 0.5, 0.75, 1)
SEED = 546
RESULTS = Path(__file__).resolve().parents[1] / "results"


class RecordedSpread(DiseaseSpread):
    def introduce_disease(self):
        super().introduce_disease()
        self.daily = [(0, 1, self.num_sick)]
        self.new_cases = 0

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


def main():
    network = Network(config.NUM_HOUSEHOLDS, config.AVG_HOUSEHOLD_SIZE,
                      config.AVG_HOUSEHOLD_WEIGHT, config.AVG_CONNECTIONS,
                      config.AVG_COMMUNITY_WEIGHT, config.NETWORK_SEED)
    RESULTS.mkdir(exist_ok=True, parents=True)
    fig, ax = plt.subplots(figsize=(10, 6))
    with (RESULTS / "daily_cases.csv").open("w", newline="") as daily_file, (
        RESULTS / "peaks.csv"
    ).open("w", newline="") as peak_file:
        daily = csv.writer(daily_file)
        peaks = csv.writer(peak_file)
        daily.writerow(["isolation_probability", "day", "new_cases", "active_cases"])
        peaks.writerow(["isolation_probability", "peak_day", "peak_new_cases", "duration_days", "total_infected"])
        for probability in PROBABILITIES:
            print(f"Simulating {probability:.0%} isolation...", flush=True)
            run = RecordedSpread(deepcopy(network), probability, SEED,
                                 config.MEAN_LATENT_PERIOD, config.MEAN_PRESYMPTOMATIC_PERIOD,
                                 config.MEAN_INFECTIOUS_PERIOD, config.STANDARD_DEVIATION,
                                 config.BASE_TRANSMISSION_PROBABILITY)
            daily.writerows((probability, *row) for row in run.daily)
            day, count, _ = max(run.daily, key=lambda row: row[1])
            days, cases, _ = zip(*run.daily)
            peaks.writerow([probability, day, count, run.get_total_sim_time(), sum(cases)])
            line, = ax.plot(days, cases, label=f"{probability:.0%} (day {day})")
            ax.scatter(day, count, color=line.get_color(), zorder=3)
    ax.set(title="Daily new infections by self-isolation probability",
           xlabel="Simulation day", ylabel="New infections (people)", ylim=(0, None))
    ax.legend(title="Isolation probability (first peak)")
    fig.tight_layout()
    fig.savefig(RESULTS / "spread_curves.png", dpi=180)
    plt.close(fig)
    print(f"Saved results to {RESULTS}")


if __name__ == "__main__":
    main()
