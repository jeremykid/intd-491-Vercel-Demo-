"use client";

import PlotlyChart from "@/components/PlotlyChart";

type PredictionChartProps = {
  probabilities: number[] | null;
};

export function PredictionChart({ probabilities }: PredictionChartProps) {
  if (!probabilities) {
    return (
      <div className="chart-placeholder">
        Run a prediction to see the class probabilities for digits 0 through 9.
      </div>
    );
  }

  return (
    <PlotlyChart
      className="chart-frame"
      config={{ displayModeBar: false, responsive: true }}
      data={[
        {
          type: "bar",
          x: Array.from({ length: 10 }, (_, index) => index),
          y: probabilities,
          marker: {
            color: probabilities.map((value, index) =>
              value === Math.max(...probabilities)
                ? "#cc6b2c"
                : index % 2 === 0
                  ? "#8fb3da"
                  : "#2868b2"
            )
          },
          hovertemplate: "Digit %{x}<br>Probability %{y:.3f}<extra></extra>"
        }
      ]}
      layout={{
        autosize: true,
        height: 320,
        margin: { t: 12, l: 48, r: 18, b: 44 },
        paper_bgcolor: "rgba(0,0,0,0)",
        plot_bgcolor: "rgba(0,0,0,0)",
        xaxis: {
          title: { text: "Digit" },
          tickmode: "array",
          tickvals: Array.from({ length: 10 }, (_, index) => index)
        },
        yaxis: {
          title: { text: "Probability" },
          gridcolor: "rgba(30, 35, 48, 0.12)",
          range: [0, 1]
        }
      }}
      style={{ width: "100%", height: "320px" }}
      useResizeHandler
    />
  );
}

