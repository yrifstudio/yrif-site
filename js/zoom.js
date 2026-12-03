// Zoom into a tile: the tile grows to fill the screen in its world's colour, then the world page opens.
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var busy = false;

  document.querySelectorAll('a.tile').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (reduce || busy || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      if (!document.body.animate) return;
      e.preventDefault();
      busy = true;

      var r = a.getBoundingClientRect();
      var vw = window.innerWidth, vh = window.innerHeight;
      var z = document.createElement('div');
      z.className = 'zoom ' + a.dataset.world;
      z.innerHTML = '<span>' + a.querySelector('span').textContent + '</span>';
      z.style.cssText = 'left:0;top:0;width:' + vw + 'px;height:' + vh + 'px;';
      document.body.appendChild(z);

      // Start exactly over the tile (via clip-path), end full screen.
      var from = 'inset(' + r.top + 'px ' + (vw - r.right) + 'px ' + (vh - r.bottom) + 'px ' + r.left + 'px round 22px)';
      var ease = 'cubic-bezier(.7,0,.25,1)';
      z.animate([{ clipPath: from }, { clipPath: 'inset(0px 0px 0px 0px round 0px)' }],
        { duration: 750, easing: ease, fill: 'forwards' });

      // The label flies toward the camera and dissolves: you pass through it.
      var cx = r.left + r.width / 2 - vw / 2, cy = r.top + r.height / 2 - vh / 2;
      var big = a.classList.contains('main') ? 1 : 0.45;
      z.querySelector('span').animate([
        { transform: 'translate(' + cx + 'px,' + cy + 'px) scale(' + big + ')', opacity: 1, filter: 'blur(0)' },
        { transform: 'translate(0,0) scale(2.2)', opacity: 1, offset: .6, filter: 'blur(0)' },
        { transform: 'translate(0,0) scale(9)', opacity: 0, filter: 'blur(6px)' }
      ], { duration: 900, easing: ease, fill: 'forwards' });

      // The rest of the home moves toward the tile, as if the camera dives in.
      var stage = document.querySelector('.stage');
      stage.style.transformOrigin = (r.left + r.width / 2) + 'px ' + (r.top + r.height / 2 + window.scrollY - stage.offsetTop) + 'px';
      stage.animate([{ transform: 'scale(1)', opacity: 1 }, { transform: 'scale(1.6)', opacity: 0 }],
        { duration: 750, easing: ease, fill: 'forwards' });

      setTimeout(function () { location.href = a.href; }, 820);
    });
  });

  // Coming back with the Back button: reset the home.
  window.addEventListener('pageshow', function (e) {
    if (!e.persisted) return;
    busy = false;
    document.querySelectorAll('.zoom').forEach(function (z) { z.remove(); });
    var s = document.querySelector('.stage');
    if (s) s.getAnimations().forEach(function (an) { an.cancel(); });
  });
})();
