(() => {
    const oc = document.getElementById('offcanvasMenu');
    const btn = document.getElementById('btnCloseOutside');
    if (!oc || !btn) return;
    function positionBtn() {
        const rect = oc.getBoundingClientRect();
        const width = rect.width || 0;
        const gap = 8;
        btn.style.left = '';
        btn.style.right = '';
        if (oc.classList.contains('offcanvas-end')) {
            btn.style.right = (width + gap) + 'px';
        } else if (oc.classList.contains('offcanvas-start')) {
            btn.style.left = (width + gap) + 'px';
        }
    }
    oc.addEventListener('shown.bs.offcanvas', () => {
        positionBtn();
        btn.style.display = 'block';
    });
    oc.addEventListener('hidden.bs.offcanvas', () => {
        btn.style.display = 'none';
    });
    window.addEventListener('resize', () => {
        if (oc.classList.contains('show')) positionBtn();
    });
    btn.addEventListener('click', () => {
        bootstrap.Offcanvas.getOrCreateInstance(oc).hide();
    });
})();