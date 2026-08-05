# Kate n=1 2026 Measurement Tables

Small derived measurement tables from the `brain-mri-segmentation` research
project.

Tracked here:

- `measurement_summary.csv`: compact key-value metrics for visualization and
  report cards;
- `method_status_matrix.csv`: method branch status and next action;
- `failure_notes.csv`: failure-mode table.

Not tracked here:

- raw MRI files;
- FreeSurfer/FastSurfer subject folders;
- `.nii`, `.nii.gz`, `.mgz`, `.mgh`;
- runtime logs.

The source research artifacts live in:

```text
D:\projects\02_academia\brain-mri-segmentation
```

Scientific interpretation rule:

Stability and consistency metrics are not anatomical ground truth. Visualizations
should label these as reproducibility/stability measurements unless visual QC or
manual reference labels support stronger claims.

