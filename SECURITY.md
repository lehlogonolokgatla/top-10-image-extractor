# Security Notes

## Runtime Defaults

- `GRADIO_SHARE` defaults to `false`
- debug JSON output is hidden unless `SHOW_DEBUG_JSON=true`

## Dependency Hygiene

Runtime dependencies are intentionally minimal and set to patched minimums:
- `gradio>=6.7.0`
- `pillow>=12.1.1`
- `numpy>=2.2.6`
- `scipy>=1.15.3`

## File Handling

- Uploaded images are written to unique temporary files
- Temporary files are always deleted in a `finally` block

## Recommended Ongoing Practices

- Run dependency audit monthly
- Pin versions before major public demos
- Keep environments isolated and non-root in production
