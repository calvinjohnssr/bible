(function(){
  /* Round 4 Phase 2 (design register Cycle 18, CG-D87): the catalogue
     drawer is a pure-CSS mechanism (a checkbox toggled by its labels) and
     works with JavaScript disabled. This script is ENHANCEMENT ONLY:
     Escape closes the drawer, opening moves focus into it, closing
     returns focus to the Menu label. Nothing here gates the drawer. */
  var box=document.getElementById('bp-menu');
  if(!box) return;
  var btn=document.querySelector('label.menubtn[for="bp-menu"]');
  var close=document.querySelector('label.drawer-close[for="bp-menu"]');
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'&&box.checked){
      box.checked=false;
      if(btn&&btn.focus) btn.focus();
    }
  });
  box.addEventListener('change',function(){
    if(box.checked){ if(close&&close.focus) close.focus(); }
    else if(btn&&btn.focus&&document.activeElement&&
            document.activeElement.closest&&
            document.activeElement.closest('.drawer')){ btn.focus(); }
  });
})();
