// Menu hambúrguer
    const btn = document.getElementById("menu-btn");
    const menu = document.getElementById("mobile-menu");
    const iconOpen = document.getElementById("icon-open");
    const iconClose = document.getElementById("icon-close");
    const modal = document.getElementById('modalConfirmacao');

    btn.addEventListener("click", () => {
      menu.classList.toggle("hidden");
      iconOpen.classList.toggle("hidden");
      iconClose.classList.toggle("hidden");
    });

    // Agendamento
    const MESES = ['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro'];
    const HORARIOS = ['08:00','09:00','10:00','11:00','13:00','14:00','15:00','16:00'];

    const hoje = new Date();
    hoje.setHours(0, 0, 0, 0);
    let ano = hoje.getFullYear();
    let mes = hoje.getMonth();
    let diaSel = null;
    let horaSel = null;

    const $dias = document.getElementById("dias");
    const $mes = document.getElementById("mes");
    const $prev = document.getElementById("prev");
    const $horas = document.getElementById("horas");
    const $confirmar = document.getElementById("confirmar");
    

    // A cor de "selecionado" vem do aria-pressed (variante aria-pressed: do Tailwind)
    const CLASSE_DIA = "mx-auto w-9 h-9 md:w-11 md:h-11 rounded-full transition hover:bg-[#fde2e4] aria-pressed:bg-[#D70F0F] aria-pressed:text-white aria-pressed:font-bold disabled:text-gray-300 disabled:cursor-not-allowed disabled:hover:bg-transparent";
    const CLASSE_HORA = "border border-gray-200 bg-white rounded-xl py-2.5 md:py-3 text-sm md:text-lg font-semibold transition hover:bg-[#D70F0F] hover:text-white hover:border-[#D70F0F] aria-pressed:bg-[#D70F0F] aria-pressed:text-white aria-pressed:border-[#D70F0F]";

    function atualizarBotao() {
      $confirmar.disabled = !(diaSel && horaSel);
      
    }

    function renderCalendario() {
      $mes.textContent = `${MESES[mes]} de ${ano}`;
      $prev.disabled = ano === hoje.getFullYear() && mes === hoje.getMonth();
      $dias.innerHTML = "";

      const primeiroDia = new Date(ano, mes, 1).getDay();
      const totalDias = new Date(ano, mes + 1, 0).getDate();

      for (let i = 0; i < primeiroDia; i++) $dias.appendChild(document.createElement("span"));

      for (let d = 1; d <= totalDias; d++) {
        const data = new Date(ano, mes, d);
        const b = document.createElement("button");
        b.type = "button";
        b.textContent = d;
        b.className = CLASSE_DIA;
        b.disabled = data < hoje || data.getDay() === 0; // passado ou domingo
        b.setAttribute("aria-pressed", String(!!diaSel && data.getTime() === diaSel.getTime()));
        b.addEventListener("click", () => { diaSel = data; renderCalendario(); atualizarBotao(); });
        $dias.appendChild(b);
      }
    }

    function renderHorarios() {
      $horas.innerHTML = "";
      HORARIOS.forEach(h => {
        const b = document.createElement("button");
        b.type = "button";
        b.textContent = h;
        b.className = CLASSE_HORA;
        b.setAttribute("aria-pressed", String(h === horaSel));
        b.addEventListener("click", () => { horaSel = h; renderHorarios(); atualizarBotao(); });
        $horas.appendChild(b);
      });
    }

    $prev.addEventListener("click", () => {
      mes--;
      if (mes < 0) { mes = 11; ano--; }
      renderCalendario();
    });

    document.getElementById("next").addEventListener("click", () => {
      mes++;
      if (mes > 11) { mes = 0; ano++; }
      renderCalendario();
    });

      renderCalendario();
      renderHorarios(); 

function abrirModal() {
  modal.classList.remove('hidden');
  modal.classList.add('flex');
}

function fecharModal() {
  modal.classList.add('hidden');
  modal.classList.remove('flex');
}

$confirmar.addEventListener('click', abrirModal);

// fechar clicando fora do card
modal.addEventListener('click', (e) => {
  if (e.target === modal) fecharModal();
});

// fechar com Esc
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') fecharModal();
});