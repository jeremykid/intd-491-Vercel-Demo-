"use client";

import type { MnistStats } from "@/lib/types";

import PlotlyChart from "@/components/PlotlyChart";

type ClassDistributionChartProps = {
  counts: MnistStats["class_counts"]["train"];
  labels: MnistStats["labels"];
};

export function ClassDistributionChart({
  counts,
  labels
}: ClassDistributionChartProps) {
  return (
    <PlotlyChart
      className="chart-frame"
      config={{ displayModeBar: false, responsive: true }}
      data={[
        {
          type: "bar",
          x: labels,
          y: counts,
          marker: {
            color: "#2868b2",
            line: {
              color: "#163c66",
              width: 1
            }
          },
          hovertemplate: "Digit %{x}<br>Count %{y}<extra></extra>"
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
          tickvals: labels
        },
        yaxis: {
          title: { text: "Training Samples" },
          gridcolor: "rgba(30, 35, 48, 0.12)"
        }
      }}
      style={{ width: "100%", height: "320px" }}
      useResizeHandler
    />
  );
}

