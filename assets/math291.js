/* Interactive controller for Math 291: Command Finder, Test Bank, MCQ Quiz, Video Facades & Copy */
(function(){
  'use strict';
  var d=document,$$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};
  var isAr=d.documentElement.lang==='ar';

  /* ---------- YouTube click-to-play facade ---------- */
  $$('.vcard[data-yt]').forEach(function(card){
    var play=card.querySelector('.vplay,.vthumb');
    if(!play)return;
    card.addEventListener('click',function(){
      if(card.classList.contains('playing'))return;
      var id=card.getAttribute('data-yt'),title=card.getAttribute('data-title')||'Math 291 Video';
      var th=card.querySelector('.vthumb');if(!th)return;
      card.classList.add('playing');
      var ifr=d.createElement('iframe');
      ifr.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(id)+'?autoplay=1&rel=0';
      ifr.title=title;
      ifr.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      ifr.allowFullscreen=true;
      th.innerHTML='';
      th.appendChild(ifr);
    });
  });

  /* ---------- Copy Maple code ---------- */
  d.addEventListener('click',function(e){
    var btn=e.target.closest('[data-copy]');
    if(!btn)return;
    var code=btn.getAttribute('data-copy');
    if(!navigator.clipboard)return;
    navigator.clipboard.writeText(code).then(function(){
      var sp=btn.querySelector('span');
      if(!sp)return;
      var orig=sp.textContent;
      sp.textContent=isAr?'تم النسخ ✓':'Copied ✓';
      btn.classList.add('copied');
      setTimeout(function(){sp.textContent=orig;btn.classList.remove('copied')},1500);
    }).catch(function(){});
  });

  /* ---------- Command Finder ---------- */
  $$('[data-cmd-finder]').forEach(function(root){
    var input=root.querySelector('[data-cmd-input]');
    var grid=root.querySelector('[data-cmd-grid]');
    var countEl=root.querySelector('[data-cmd-count]');
    var emptyEl=root.querySelector('[data-cmd-empty]');
    var pills=$$('.fpill',root);
    var cards=$$('.cmd-card',grid);
    var expandBtn=root.querySelector('[data-expand-cmds]');
    var expanded=root.getAttribute('data-compact')!=='1';
    var activeLab='all',activePkg='';

    if(expandBtn){
      expandBtn.addEventListener('click',function(){
        expanded=true;
        expandBtn.style.display='none';
        apply();
      });
    }

    cards.forEach(function(card){
      var head=card.querySelector('.cmd-head');
      if(!head)return;
      head.addEventListener('click',function(){
        var open=card.classList.toggle('open');
        head.setAttribute('aria-expanded',open?'true':'false');
      });
    });

    function apply(){
      var q=(input?input.value:'').trim().toLowerCase();
      var filtering=q!==''||activeLab!=='all'||activePkg!=='';
      var shown=0;
      cards.forEach(function(card,idx){
        var okLab=activeLab==='all'||card.getAttribute('data-lab')===activeLab;
        var okPkg=!activePkg||card.getAttribute('data-pkg')===activePkg;
        var okQ=!q||card.getAttribute('data-q').indexOf(q)!==-1;
        var okCap=expanded||filtering||idx<12;
        var vis=okLab&&okPkg&&okQ&&okCap;
        card.hidden=!vis;
        if(vis){
          shown++;
          if(q&&q.length>=2&&shown<=4){
            card.classList.add('open');
            var h=card.querySelector('.cmd-head');if(h)h.setAttribute('aria-expanded','true');
          }
        }
      });
      if(expandBtn)expandBtn.style.display=(expanded||filtering)?'none':'';
      if(countEl){
        var total=filtering?shown:(expanded?cards.length:cards.length);
        countEl.innerHTML=isAr?('يعرض <b>'+shown+'</b>'+(filtering?'':' من '+total)+' أمر'):('Showing <b>'+shown+'</b>'+(filtering?'':' of '+total)+' commands');
      }
      if(emptyEl)emptyEl.hidden=shown>0;
    }

    pills.forEach(function(p){
      p.addEventListener('click',function(){
        pills.forEach(function(x){x.classList.remove('act')});
        p.classList.add('act');
        activeLab=p.getAttribute('data-lab')||'all';
        activePkg=p.getAttribute('data-pkg')||'';
        if(!p.hasAttribute('data-lab'))activeLab='all';
        apply();
      });
    });
    if(input){
      input.addEventListener('input',apply);
      try{
        var sp=new URLSearchParams(location.search);
        if(sp.get('q')){input.value=sp.get('q');apply()}
      }catch(e){}
    }else{apply()}
  });

  /* ---------- Test Bank & MCQ Quiz ---------- */
  $$('[data-tb-app]').forEach(function(app){
    var tabs=$$('.tb-tab',app),panes=$$('.tb-pane',app);
    function switchTab(name){
      tabs.forEach(function(t){
        var on=t.getAttribute('data-tab')===name;
        t.classList.toggle('act',on);
        t.setAttribute('aria-selected',on?'true':'false');
      });
      panes.forEach(function(p){
        var on=p.getAttribute('data-pane')===name;
        p.hidden=!on;
        p.classList.toggle('act',on);
      });
    }
    tabs.forEach(function(t){t.addEventListener('click',function(){switchTab(t.getAttribute('data-tab'))})});

    var labPills=$$('[data-qlab]',app),kindPills=$$('[data-qkind]',app),qcards=$$('.qcard',app);
    var visCountEl=app.querySelector('[data-vis-count]'),mCountEl=app.querySelector('[data-mcount]'),mPbar=app.querySelector('[data-mpbar]');
    var selLab='all',selKind='all';
    var STORE='bg_m291_master_v1';
    var mastered={};
    try{mastered=JSON.parse(localStorage.getItem(STORE)||'{}')||{}}catch(e){mastered={}}

    function saveMaster(){try{localStorage.setItem(STORE,JSON.stringify(mastered))}catch(e){}}
    function syncMasterUI(){
      var done=0;
      qcards.forEach(function(c){
        var id=c.getAttribute('data-qid'),on=!!mastered[id];
        c.classList.toggle('is-mastered',on);
        var btn=c.querySelector('[data-master]');
        if(btn)btn.setAttribute('aria-pressed',on?'true':'false');
        if(on)done++;
      });
      if(mCountEl)mCountEl.textContent=done;
      if(mPbar)mPbar.style.width=(qcards.length?(done/qcards.length*100):0).toFixed(1)+'%';
    }
    function applyQFilter(){
      var n=0;
      qcards.forEach(function(c){
        var okL=selLab==='all'||c.getAttribute('data-lab')===selLab;
        var okK=selKind==='all'||c.getAttribute('data-kind')===selKind;
        var vis=okL&&okK;
        c.hidden=!vis;
        if(vis)n++;
      });
      if(visCountEl)visCountEl.textContent=n+' '+(isAr?'سؤال ظاهر':'questions shown');
    }

    labPills.forEach(function(p){
      p.addEventListener('click',function(){
        labPills.forEach(function(x){x.classList.remove('act')});
        p.classList.add('act');selLab=p.getAttribute('data-qlab');applyQFilter();
      });
    });
    kindPills.forEach(function(p){
      p.addEventListener('click',function(){
        kindPills.forEach(function(x){x.classList.remove('act')});
        p.classList.add('act');selKind=p.getAttribute('data-qkind');applyQFilter();
      });
    });

    qcards.forEach(function(c){
      var rev=c.querySelector('[data-reveal]'),ans=c.querySelector('.qans'),mbtn=c.querySelector('[data-master]');
      if(rev&&ans){
        rev.addEventListener('click',function(){
          var wasHidden=ans.hidden;
          ans.hidden=!wasHidden;
          c.classList.toggle('is-open',wasHidden);
          rev.textContent=wasHidden?rev.getAttribute('data-hide'):rev.getAttribute('data-show');
        });
      }
      if(mbtn){
        mbtn.addEventListener('click',function(){
          var id=mbtn.getAttribute('data-master');
          mastered[id]=!mastered[id];
          if(!mastered[id])delete mastered[id];
          saveMaster();syncMasterUI();
        });
      }
    });

    var revAll=app.querySelector('[data-reveal-all]'),hideAll=app.querySelector('[data-hide-all]'),resetM=app.querySelector('[data-reset-master]');
    if(revAll)revAll.addEventListener('click',function(){
      qcards.forEach(function(c){
        if(c.hidden)return;
        var ans=c.querySelector('.qans'),rev=c.querySelector('[data-reveal]');
        if(ans)ans.hidden=false;c.classList.add('is-open');
        if(rev)rev.textContent=rev.getAttribute('data-hide');
      });
    });
    if(hideAll)hideAll.addEventListener('click',function(){
      qcards.forEach(function(c){
        var ans=c.querySelector('.qans'),rev=c.querySelector('[data-reveal]');
        if(ans)ans.hidden=true;c.classList.remove('is-open');
        if(rev)rev.textContent=rev.getAttribute('data-show');
      });
    });
    if(resetM)resetM.addEventListener('click',function(){mastered={};saveMaster();syncMasterUI()});

    /* URL deep linking (?lab=1&type=err&tab=quiz) */
    try{
      var sp=new URLSearchParams(location.search);
      if(sp.get('tab')==='quiz')switchTab('quiz');
      if(sp.get('lab')){
        var lp=app.querySelector('[data-qlab="'+sp.get('lab')+'"]');
        if(lp)lp.click();
      }
      if(sp.get('type')){
        var kp=app.querySelector('[data-qkind="'+sp.get('type')+'"]');
        if(kp)kp.click();
      }
    }catch(e){}
    syncMasterUI();

    /* ---------- MCQ Quiz ---------- */
    var mcqList=app.querySelector('[data-mcq-list]');
    var mcards=$$('.mcard',mcqList);
    var scoreEl=app.querySelector('[data-qscore]'),doneEl=app.querySelector('[data-qdone]'),streakEl=app.querySelector('[data-qstreak]');
    var shufBtn=app.querySelector('[data-qshuffle]'),rstBtn=app.querySelector('[data-qreset]');
    var score=0,done=0,streak=0;

    function updateHud(){
      if(scoreEl)scoreEl.textContent=score;
      if(doneEl)doneEl.textContent=done;
      if(streakEl)streakEl.textContent=streak+' 🔥';
    }
    mcards.forEach(function(card){
      var ans=parseInt(card.getAttribute('data-ans'),10);
      var opts=$$('.mopt',card),why=card.querySelector('.mwhy'),stat=card.querySelector('.mstat');
      opts.forEach(function(opt){
        opt.addEventListener('click',function(){
          if(card.classList.contains('answered'))return;
          card.classList.add('answered');
          var picked=parseInt(opt.getAttribute('data-oi'),10);
          var ok=picked===ans;
          done++;
          if(ok){score++;streak++;opt.classList.add('ok');if(stat)stat.textContent=isAr?'صحيح ✓':'Correct ✓';card.classList.add('m-ok')}
          else{streak=0;opt.classList.add('bad');if(opts[ans])opts[ans].classList.add('ok');if(stat)stat.textContent=isAr?'راجع الحل':'Review';card.classList.add('m-bad')}
          opts.forEach(function(x){x.disabled=true});
          if(why)why.hidden=false;
          updateHud();
        });
      });
    });
    if(rstBtn)rstBtn.addEventListener('click',function(){
      score=0;done=0;streak=0;updateHud();
      mcards.forEach(function(c){
        c.classList.remove('answered','m-ok','m-bad');
        var st=c.querySelector('.mstat');if(st)st.textContent='';
        var wy=c.querySelector('.mwhy');if(wy)wy.hidden=true;
        $$('.mopt',c).forEach(function(o){o.disabled=false;o.classList.remove('ok','bad')});
      });
    });
    if(shufBtn&&mcqList)shufBtn.addEventListener('click',function(){
      var arr=mcards.slice();
      for(var i=arr.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var tmp=arr[i];arr[i]=arr[j];arr[j]=tmp}
      arr.forEach(function(el){mcqList.appendChild(el)});
    });
  });
})();
