(function(){
  /* D-29 (Cross-Walk 015): the 'js' class is the ONLY thing that makes the
     tab behaviour possible. The static markup hides nothing — with
     JavaScript unavailable every view below simply stands open on the
     page. Hiding happens here, at runtime, and nowhere else. */
  document.documentElement.classList.add('js');
  var buttons=Array.prototype.slice.call(document.querySelectorAll('nav.main button[data-view]'));
  var views=Array.prototype.slice.call(document.querySelectorAll('section.view'));
  function show(id){
    /* Round 4 Phase 2: the homepage's tab bar is gone — the views are
       stacked page content and NOTHING hides them. When tab buttons
       exist (the harness world), the original tab behaviour runs
       unchanged. */
    if(buttons.length){views.forEach(function(s){s.hidden=s.id!==id;});}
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
  /* D-38/D-52 (Cross-Walk 019): the shared navigation links to homepage
     views by fragment (index.html#tracks, #claims, #recent). Honour the
     fragment at load so those links land on the view they name; without
     JavaScript every view stands open anyway (D-29), so the fragment is
     an enhancement, never a gate. */
  var initial=(location.hash||'').replace('#','');
  show(views.some(function(s){return s.id===initial;})?initial:'home');
  /* No tab buttons on the page (Phase 2): every view stands open, so the
     feed loads on arrival instead of on a tab click. */
  if(!buttons.length){loadRecent();}

  /* The recent feed — S-08 + D-34 (Cross-Walk 016).
     State machine: idle -> loading -> loaded | failed. The feed counts as
     loaded ONLY after a response has arrived, passed its HTTP-status and
     schema checks, and rendered; a transient failure can therefore never
     mark the feed loaded for the rest of the session (the defect S-08
     named in the previous version, which set its flag before the fetch).
     Failures retry automatically with backoff (bounded), never twice at
     once; after the last attempt the section shows an error state with a
     manual retry button and a link to the permanent archive (D-34).
     Rendering is DOM construction + textContent throughout (SR-1): feed
     text is inserted as text, never as markup. */
  var MAX_AUTO_RETRIES=2, RETRY_DELAYS=[1500,4000];
  var feedState='idle', feedAttempts=0, retryTimer=null;
  function validFeed(items){
    if(!Array.isArray(items)) return false;
    return items.every(function(it){
      return it && typeof it==='object'
        && typeof it.timestamp==='string' && !isNaN(new Date(it.timestamp).getTime())
        && typeof it.title==='string' && typeof it.kind==='string'
        && typeof it.summary==='string';
    });
  }
  function clearList(list){ while(list.firstChild){list.removeChild(list.firstChild);} }
  function renderFeed(items){
    var now=Date.now(), day=24*60*60*1000;
    var list=document.getElementById('recent-list'), empty=document.getElementById('recent-empty');
    /* ENG-02 (Cross-Walk 019): the window is the PRECEDING 24 hours —
       0 <= (now - ts) < 24h. A future timestamp yields a negative
       difference and must NOT pass (the previous form, diff < day alone,
       admitted every future-dated entry). */
    var fresh=items.filter(function(it){
      var d=now-new Date(it.timestamp).getTime();
      return d>=0 && d<day;
    });
    document.getElementById('recent-when').textContent='As of '+new Date(now).toLocaleString()+'.';
    clearList(list);
    empty.hidden=fresh.length>0;
    fresh.forEach(function(it){
      var art=document.createElement('article'); art.className='version';
      var h=document.createElement('h3'); h.textContent=it.title;
      var meta=document.createElement('p'); meta.className='vmeta';
      meta.textContent=new Date(it.timestamp).toLocaleString()+' · '+it.kind;
      var sum=document.createElement('p'); sum.textContent=it.summary;
      art.appendChild(h); art.appendChild(meta); art.appendChild(sum);
      list.appendChild(art);
    });
  }
  function renderFeedError(){
    var list=document.getElementById('recent-list');
    clearList(list);
    var p=document.createElement('p'); p.className='small';
    p.textContent='The last-24-hours feed could not be loaded. ';
    var btn=document.createElement('button'); btn.type='button'; btn.textContent='Try again';
    btn.addEventListener('click',function(){ feedAttempts=0; attemptFeed(); });
    p.appendChild(btn);
    var arch=document.createElement('p'); arch.className='small';
    arch.appendChild(document.createTextNode('Everything in the feed also stands permanently in the '));
    var a=document.createElement('a'); a.href='docs.html'; a.textContent='Document Library';
    arch.appendChild(a);
    arch.appendChild(document.createTextNode(' — the permanent archive of the record.'));
    list.appendChild(p); list.appendChild(arch);
  }
  function attemptFeed(){
    if(feedState==='loading'||feedState==='loaded') return;  /* no duplicates, no reloads */
    if(retryTimer!==null) return;  /* an automatic retry is already scheduled */
    feedState='loading'; feedAttempts+=1;
    fetch('recent.json').then(function(r){
      if(!r.ok) throw new Error('HTTP '+r.status);
      return r.json();
    }).then(function(items){
      if(!validFeed(items)) throw new Error('feed failed schema validation');
      /* ENG-01 (Cross-Walk 019): 'loaded' is entered only AFTER rendering
         has succeeded. A render failure falls into the catch below and
         follows the retry path — it can never strand the feed in the
         loaded state with nothing on the page. */
      renderFeed(items);
      feedState='loaded';
    }).catch(function(){
      if(feedAttempts<=MAX_AUTO_RETRIES){
        feedState='idle';  /* allow the scheduled retry to run */
        retryTimer=setTimeout(function(){ retryTimer=null; attemptFeed(); }, RETRY_DELAYS[feedAttempts-1]);
      }else{
        feedState='failed';
        renderFeedError();
      }
    });
  }
  function loadRecent(){
    if(feedState==='failed'){
      /* Re-entering the view after a failure offers the manual path again
         via the error state's own button; do not silently re-hammer. */
      return;
    }
    attemptFeed();
  }
})();
