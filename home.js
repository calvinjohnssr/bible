(function(){
  /* D-29 (Cross-Walk 015): the 'js' class is the ONLY thing that makes the
     tab behaviour possible. The static markup hides nothing — with
     JavaScript unavailable every view below simply stands open on the
     page. Hiding happens here, at runtime, and nowhere else. */
  document.documentElement.classList.add('js');
  var buttons=Array.prototype.slice.call(document.querySelectorAll('nav.main button[data-view]'));
  var views=Array.prototype.slice.call(document.querySelectorAll('section.view'));
  function show(id){
    views.forEach(function(s){s.hidden=s.id!==id;});
    buttons.forEach(function(b){
      var on=b.getAttribute('data-view')===id;
      b.classList.toggle('active',on);
      b.setAttribute('aria-selected',on?'true':'false');
      b.tabIndex=on?0:-1;
    });
    if(id==='recent'){loadRecent();}
  }
  buttons.forEach(function(b,i){
    b.addEventListener('click',function(){show(b.getAttribute('data-view'));});
    b.addEventListener('keydown',function(e){
      var j=null;
      if(e.key==='ArrowRight'){j=(i+1)%buttons.length;}
      else if(e.key==='ArrowLeft'){j=(i-1+buttons.length)%buttons.length;}
      else if(e.key==='Home'){j=0;}
      else if(e.key==='End'){j=buttons.length-1;}
      if(j!==null){e.preventDefault();buttons[j].focus();show(buttons[j].getAttribute('data-view'));}
    });
  });
  show('home');
  var loaded=false;
  function loadRecent(){
    if(loaded) return; loaded=true;
    fetch('recent.json').then(function(r){return r.json();}).then(function(items){
      /* S-01 standing rule (Cross-Walk 015): generated content is built
         with DOM construction and textContent — never interpolated into
         innerHTML. The feed is data, not markup. */
      var now=Date.now(), day=24*60*60*1000, list=document.getElementById('recent-list'), empty=document.getElementById('recent-empty');
      var fresh=items.filter(function(it){return now-new Date(it.timestamp).getTime()<day;});
      document.getElementById('recent-when').textContent='As of '+new Date(now).toLocaleString()+'.';
      while(list.firstChild){list.removeChild(list.firstChild);}
      if(!fresh.length){empty.hidden=false;return;}
      fresh.forEach(function(it){
        var art=document.createElement('article'); art.className='version';
        var h=document.createElement('h3'); h.textContent=it.title;
        var meta=document.createElement('p'); meta.className='vmeta';
        meta.textContent=new Date(it.timestamp).toLocaleString()+' · '+it.kind;
        var sum=document.createElement('p'); sum.textContent=it.summary;
        art.appendChild(h); art.appendChild(meta); art.appendChild(sum);
        list.appendChild(art);
      });
    }).catch(function(){
      var list=document.getElementById('recent-list');
      while(list.firstChild){list.removeChild(list.firstChild);}
      var p=document.createElement('p'); p.className='small'; p.textContent='The feed could not be loaded.';
      list.appendChild(p);
    });
  }
})();
