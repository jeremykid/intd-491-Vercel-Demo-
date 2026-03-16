You are implementing a lightweight MNIST demo app in an existing GitHub repo.

Goal:
Build a minimal, clean, English-only demo that showcases the MNIST dataset and supports backend inference on Vercel.
The app should have:
1. a dataset overview section,
2. an interactive class-distribution bar chart,
3. a drawing canvas where the user can draw a digit,
4. a backend prediction API,
5. a prediction probability bar chart for digits 0-9,
6. preprocessing/training/export scripts,
7. a clear README.

Important constraints:
- Keep the project as simple and lightweight as possible.
- Prefer minimal dependencies.
- Do not add authentication, databases, or unnecessary frameworks.
- Use Plotly for charts.
- Use a backend inference API, not browser-side inference.
- UI language must be English.
- Use preprocessed static JSON/CSV/Parquet files committed/generated in the repo for dataset metadata.
- The deployed inference path must be lightweight enough for Vercel.

Architecture requirements:
- Frontend: Next.js + TypeScript.
- Styling: minimal CSS or the repo’s existing styling approach; do not overengineer the UI.
- Charts: Plotly.
- Drawing: HTML canvas, no heavy drawing library unless already present.
- Backend inference: Vercel-compatible API endpoint.
- Training can use PyTorch locally, but the deployed inference endpoint should NOT require PyTorch.
- Export the trained small CNN weights to a lightweight format such as `.npz`, and implement inference in pure NumPy inside the API function.
- The model should be a small CNN, not logistic regression or MLP.

Deliverables:
1. Frontend page(s)
2. API endpoint for prediction
3. Data preprocessing script
4. Training/export script
5. Static dataset metadata files
6. README
7. Any minimal config needed for Vercel/local development

Functional requirements:

A. Dataset showcase
- Show a compact MNIST overview section with:
  - number of classes,
  - image size (28x28),
  - training/test set counts,
  - pixel value range,
  - a short explanation that each image can also be flattened into 784 features.
- Load this information from a generated static file, not hardcoded constants when possible.

B. Class distribution chart
- Show a Plotly bar chart with counts for digits 0-9.
- Data should come from a generated metadata file, e.g. `public/data/mnist_stats.json`.

C. Prediction demo
- Provide a drawing canvas where the user can draw a digit.
- Add buttons for:
  - Predict
  - Clear
- The canvas should be processed into a normalized 28x28 grayscale input before sending to the backend.
- The backend should return:
  - predicted digit,
  - probabilities for all 10 classes.
- Show the top prediction clearly.
- Show a Plotly bar chart of the 10 class probabilities.

D. Lightweight small CNN
- Use a very small CNN suitable for MNIST, for example:
  - Conv2d(1, 8, 3, padding=1)
  - ReLU
  - MaxPool2d(2)
  - Conv2d(8, 16, 3, padding=1)
  - ReLU
  - MaxPool2d(2)
  - Flatten
  - Linear(16*7*7, 10)
- Train locally with PyTorch in a script.
- Export weights to `.npz` for deployment.
- Implement the forward pass in NumPy for single-sample inference in the backend API.
- Keep the NumPy inference code clean and well-commented.

E. Preprocessing script
Create a script that:
- downloads/loads MNIST,
- computes dataset summary stats,
- computes class counts,
- optionally creates a very small preview table file (for example, a few flattened samples),
- writes output files into a frontend-readable directory such as `public/data/`.

F. README
Write a practical README with:
- project overview,
- stack summary,
- folder structure,
- local setup steps,
- how to run preprocessing,
- how to train/export the model,
- how to run the app locally,
- how to deploy to Vercel,
- notes about how canvas input is converted to 28x28 grayscale,
- notes about why deployed inference avoids PyTorch.

Implementation guidance:

1. Inspect the existing repo first
- Reuse the current package manager and conventions if present.
- Do not rewrite the whole repo if a minimal addition is enough.

2. Suggested file structure
Adapt as needed to the repo, but something close to this is preferred:

- app/page.tsx
- app/globals.css
- components/ClassDistributionChart.tsx
- components/PredictionChart.tsx
- components/DrawingCanvas.tsx
- api/predict.py            # or equivalent Vercel-compatible Python function
- scripts/preprocess_mnist.py
- scripts/train_and_export.py
- model/mnist_cnn_weights.npz
- public/data/mnist_stats.json
- public/data/mnist_preview.csv   # optional, small only
- README.md
- requirements.txt
- vercel.json               # only if needed

3. Prediction API contract
Use a simple JSON contract like:
Request:
{
  "image": [[...28 values...], ... 28 rows total ...]
}
or
{
  "pixels": [784 normalized values]
}

Response:
{
  "predicted_digit": 7,
  "probabilities": [0.01, 0.02, ... 10 values total ...]
}

4. Canvas preprocessing
- Make sure the frontend converts the canvas drawing into a 28x28 grayscale image.
- Normalize pixel values to the same range used during training.
- Be careful about foreground/background inversion so that user drawings match MNIST format.

5. Keep deployment lean
- Do not put PyTorch in the deployed runtime path.
- Keep the deployed API dependency list as small as possible.
- Avoid large assets and unnecessary sample files.

6. UI expectations
- Single-page experience is preferred.
- Clean and simple layout.
- English labels only.
- Show the dataset chart and prediction demo on the same page.
- Make the result obvious and classroom-demo friendly.

7. Code quality
- Write code that is straightforward and easy to explain in class.
- Add comments only where they improve understanding.
- Avoid unnecessary abstractions.
- Make sure the app works end-to-end.

Acceptance criteria:
- The homepage renders successfully.
- The class distribution chart loads from generated metadata.
- The drawing canvas works.
- Clicking Predict calls the backend API.
- The backend returns a valid prediction and 10 probabilities.
- The probability bar chart updates correctly.
- There is a preprocessing script and a training/export script.
- The README is complete enough for another student to run the project.
- The deployed inference path does not depend on PyTorch.

Please implement the code directly in the repo, create any missing files, and keep the result minimal, robust, and easy to demo.
