document.addEventListener("DOMContentLoaded", () => {
  // Small frontend helper: add a confirmation prompt to forms marked with data-confirm.
  document.querySelectorAll("form[data-confirm]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (!window.confirm(form.dataset.confirm || "Are you sure?")) {
        event.preventDefault();
      }
    });
  });
});
