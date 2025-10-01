document.addEventListener("DOMContentLoaded", function () {
  const dias = document.querySelectorAll(".dia");

  dias.forEach((dia) => {
    dia.addEventListener("click", () => {
      // Alterna entre "disponível" e "indisponível"
      if (dia.classList.contains("disponivel")) {
        dia.classList.remove("disponivel");
        dia.classList.add("indisponivel");
      } else {
        dia.classList.remove("indisponivel");
        dia.classList.add("disponivel");
      }
    });
  });
});
