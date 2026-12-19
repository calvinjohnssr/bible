(function(){
  var buttons=document.querySelectorAll('nav.main button[data-view]');
  function show(id){
    document.querySelectorAll('section.view').forEach(function(s){s.hidden=s.id!==id;});
    buttons.forEach(function(b){b.classList.toggle('active',b.getAttribute('data-view')===id);});
    if(id==='recent'){loadRecent();}
  }
  buttons.forEach(function(b){b.addEventListener('click',function(){show(b.getAttribute('data-view'));});});
  var loaded=false;
  function loadRecent(){
    if(loaded) return; loaded=true;
    fetch('recent.json').then(function(r){return r.json();}).then(function(items){
      var now=Date.now(), day=24*60*60*1000, list=document.getElementById('recent-list'), empty=document.getElementById('recent-empty');
      var fresh=items.filter(function(it){return now-new Date(it.timestamp).getTime()<day;});
      document.getElementById('recent-when').textContent='As of '+new Date(now).toLocaleString()+'.';
      if(!fresh.length){list.innerHTML='';empty.hidden=false;return;}
      list.innerHTML=fresh.map(function(it){
        return '<article class="version"><h3>'+it.title+'</h3><p class="vmeta">'+new Date(it.timestamp).toLocaleString()+' · '+it.kind+'</p><p>'+it.summary+'</p></article>';
      }).join('');
    }).catch(function(){document.getElementById('recent-list').innerHTML='<p class="small">The feed could not be loaded.</p>';});
  }
})();
