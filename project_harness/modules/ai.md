# AI capability decisions

Read when the task involves model behavior, inference, datasets, evaluation or training.

- Specify input, desired output, acceptable errors, latency, deployment constraints and evaluation data before selecting a model strategy.
- Distinguish integrating an existing model/API from fine-tuning or training. The presence of AI in a product description does not establish a training requirement.
- For image-based diagnosis, verify dataset relevance, labels, class coverage and validation design. Treat confidence scores and uncertainty explicitly; do not invent accuracy or claim domain validity from a successful API response.
- Use representative held-out evaluation data. Avoid leakage across related images, subjects or acquisition sessions where relevant. Choose metrics based on the cost of false positives/negatives.
- Keep model calls behind a stable adapter so UI and domain behavior can be tested independently. Validate inputs and outputs and handle timeouts, unavailable models and uncertain results.
- Confirm data handling and provider requirements from current owning sources. Credentials stay in the native credential owner/environment, never in harness documents.
- Load specialized training/deployment guidance only after that direction is selected. Record unresolved data or evaluation limitations rather than presenting a prototype as validated.
