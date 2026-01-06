(() => {
  const year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  // mailto forma (bez backend-a)
  const form = document.getElementById("leadForm");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const fd = new FormData(form);
      const name = (fd.get("name") || "").toString().trim();
      const phone = (fd.get("phone") || "").toString().trim();
      const msg = (fd.get("msg") || "").toString().trim();

      const subject = encodeURIComponent("Upit - c&b dom");
      const body = encodeURIComponent(
        `Ime: ${name}
Telefon: ${phone}

Opis radova:
${msg}
`
      );

      window.location.href = `mailto:r.m.charlie@proton.me?subject=${subject}&body=${body}`;
    });
  }
})();
