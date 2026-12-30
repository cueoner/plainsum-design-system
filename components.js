// Behavior for the two components that need it: stepper and money field.
document.querySelectorAll('[data-stepper]').forEach((stepper) => {
  const [fewer, more] = stepper.querySelectorAll('button');
  const output = stepper.querySelector('output');
  const min = Number(stepper.dataset.min);
  const max = Number(stepper.dataset.max);
  const change = (step) => {
    const next = Math.min(max, Math.max(min, Number(output.value) + step));
    output.value = next;
    fewer.disabled = next === min;
    more.disabled = next === max;
    if (next === min && step < 0) more.focus();
    if (next === max && step > 0) fewer.focus();
  };
  fewer.addEventListener('click', () => change(-1));
  more.addEventListener('click', () => change(1));
  change(0);
});

document.querySelectorAll('[data-money]').forEach((input) => {
  const error = document.getElementById(input.dataset.money);
  input.addEventListener('blur', () => {
    const clean = input.value.replace(/[$,\s]/g, '');
    if (!clean) return;
    const valid = /^\d+(\.\d{1,2})?$/.test(clean);
    input.setAttribute('aria-invalid', String(!valid));
    error.textContent = valid ? '' : 'Enter a dollar amount, like 250 or 1,200.50.';
    if (valid) input.value = Number(clean).toLocaleString('en-US', { minimumFractionDigits: clean.includes('.') ? 2 : 0 });
  });
});
