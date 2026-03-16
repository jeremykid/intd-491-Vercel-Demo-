import { ClassDistributionChart } from "@/components/ClassDistributionChart";
import { DrawingCanvas } from "@/components/DrawingCanvas";
import { loadMnistStats } from "@/lib/loadMnistStats";

function formatRange([min, max]: [number, number]) {
  return `${min} to ${max}`;
}

export default async function HomePage() {
  const stats = await loadMnistStats();
  const overviewItems = [
    { label: "Classes", value: stats.summary.classes },
    { label: "Image Size", value: `${stats.summary.image_size[0]} x ${stats.summary.image_size[1]}` },
    { label: "Training Set", value: stats.summary.train_samples.toLocaleString() },
    { label: "Test Set", value: stats.summary.test_samples.toLocaleString() },
    { label: "Pixel Range", value: formatRange(stats.summary.pixel_value_range) },
    { label: "Flattened Features", value: stats.summary.flattened_features }
  ];

  return (
    <main className="page-shell">
      <section className="hero">
        <p className="eyebrow">INTD 491 Demo</p>
        <h1>MNIST in one page.</h1>
        <p>
          This lightweight demo shows the shape of the MNIST dataset, the training-set class
          distribution, and a backend prediction flow that turns your drawing into a 28x28 tensor
          for server-side inference.
        </p>
      </section>

      <div className="section-grid">
        <section className="section-card">
          <div className="section-card__body">
            <div className="section-card__header">
              <h2>MNIST Dataset Snapshot</h2>
              <p>
                The overview below is loaded from a generated metadata file in
                <code> public/data/mnist_stats.json</code>.
              </p>
            </div>
            <div className="overview-grid">
              {overviewItems.map((item) => (
                <div className="overview-item" key={item.label}>
                  <span className="overview-item__label">{item.label}</span>
                  <span className="overview-item__value">{item.value}</span>
                </div>
              ))}
            </div>
            <p className="section-note">
              Each grayscale digit image can also be flattened into
              <strong> {stats.summary.flattened_features}</strong> features for traditional
              tabular-style modeling or inspection.
            </p>
          </div>
        </section>

        <section className="section-card">
          <div className="section-card__body two-column">
            <div>
              <div className="section-card__header">
                <h2>Class Distribution</h2>
                <p>
                  Plotly renders the number of training samples for digits 0 through 9 using the
                  generated metadata file.
                </p>
              </div>
              <p className="section-note">
                The training split is balanced enough for a small CNN to learn quickly, with each
                digit appearing roughly five to seven thousand times.
              </p>
            </div>
            <ClassDistributionChart counts={stats.class_counts.train} labels={stats.labels} />
          </div>
        </section>

        <section className="section-card">
          <div className="section-card__body">
            <div className="section-card__header">
              <h2>Draw a Digit</h2>
              <p>
                The prediction request sends a normalized 28x28 matrix to a Vercel Python function,
                which runs the CNN with pure NumPy and returns the top class plus all probabilities.
              </p>
            </div>
            <DrawingCanvas />
          </div>
        </section>
      </div>

      <p className="footer-note">
        Preview samples are also available at <code>{stats.preview_file}</code> for quick
        inspection of flattened MNIST rows.
      </p>
    </main>
  );
}

