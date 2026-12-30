// Theme switch and live contrast ratios for the documentation page.
const probe = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
function luminance(color) {
  probe.fillStyle = color;
  probe.fillRect(0, 0, 1, 1);
  const [r, g, b] = [...probe.getImageData(0, 0, 1, 1).data].slice(0, 3)
    .map((v) => v / 255).map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}
function measure() {
  const styles = getComputedStyle(document.documentElement);
  document.querySelectorAll('.pair').forEach((pair) => {
    const [front, back] = [pair.dataset.fg, pair.dataset.bg].map((name) => luminance(styles.getPropertyValue(`--color-${name}`).trim()));
    const ratio = (Math.max(front, back) + 0.05) / (Math.min(front, back) + 0.05);
    pair.querySelector('[data-ratio]').textContent = `${(Math.floor(ratio * 10) / 10).toFixed(1)} to 1`;
  });
}
document.querySelector('#theme').addEventListener('change', (event) => {
  if (event.target.value) document.documentElement.dataset.theme = event.target.value;
  else delete document.documentElement.dataset.theme;
  measure();
});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', measure);
measure();
