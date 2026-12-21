// The Tim Project \u2014 shared page behaviour (externalised Dec 21, 2026;
// previously three inline snippets: the js-class head snippet, the nav
// Escape-to-close handler, and the table overflow marker).
document.documentElement.classList.add('js');
document.addEventListener('keydown',function(e){if(e.key==='Escape'){var t=document.getElementById('tp-menu-toggle');if(t&&t.checked){t.checked=false;}}});
(function(){
  function mark(){
    var boxes = document.querySelectorAll('.tblbox');
    for (var i = 0; i < boxes.length; i++) {
      var w = boxes[i].querySelector('.tblwrap');
      if (!w) continue;
      boxes[i].setAttribute('data-overflow', w.scrollWidth > w.clientWidth + 1 ? '1' : '0');
    }
  }
  window.addEventListener('load', mark);
  window.addEventListener('resize', mark);
  mark();
})();
