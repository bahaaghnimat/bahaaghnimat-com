/* Bahaa Ghnimat — motion engine (vanilla, no dependencies) */
(function(){
  'use strict';
  var d=document,w=window,B=d.body;
  var reduce=w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine=w.matchMedia('(hover:hover) and (pointer:fine)').matches;
  var $=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};
  var lerp=function(a,b,t){return a+(b-a)*t};

  /* ---------- preloader ---------- */
  var loader=$('#loader');
  function startReveal(){B.classList.add('ready');B.classList.remove('loading');setTimeout(kick,350)}
  if(loader){
    var n=0,cnt=$('.count',loader),bar=$('.bar i',loader),t0=performance.now(),dur=reduce?10:1500;
    (function tick(now){
      var p=Math.min(1,(now-t0)/dur);n=Math.round(p*100);
      cnt.textContent=String(n).padStart(3,'0');bar.style.width=n+'%';
      if(p<1)requestAnimationFrame(tick);else setTimeout(startReveal,150);
    })(t0);
    setTimeout(function(){if(!B.classList.contains('ready'))startReveal()},4000);
  }else{B.classList.add('ready');setTimeout(kick,100)}

  /* ---------- split text ---------- */
  $$('.split').forEach(function(el){
    var words=el.textContent.trim().split(/\s+/),i=0;
    el.setAttribute('aria-label',el.textContent.trim());
    el.innerHTML=words.map(function(x){return '<span class="w" aria-hidden="true"><span style="--i:'+(i++)+'">'+x+'</span></span>'}).join(' ');
  });

  /* ---------- reveal on scroll ---------- */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.dataset.count!==undefined)countUp(e.target)}})},{threshold:.15,rootMargin:'0px 0px -6% 0px'});
  var kicked=false;
  function kick(){if(kicked)return;kicked=true;$$('.rv,.split,.job,[data-count]').forEach(function(e){io.observe(e)});roleLoop()}

  /* ---------- counters ---------- */
  function countUp(el){
    var to=parseFloat(el.dataset.count),dur=1800,t0=performance.now(),suf=el.dataset.suffix||'';
    (function f(now){var p=Math.min(1,(now-t0)/dur),e=1-Math.pow(1-p,4);el.firstChild.nodeValue=Math.round(to*e);if(p<1)requestAnimationFrame(f)})(t0);
  }

  /* ---------- role typewriter ---------- */
  function roleLoop(){
    var el=$('#role .t');if(!el)return;
    var list=JSON.parse($('#role').dataset.roles),i=0,j=0,del=false;
    if(reduce){el.textContent=list[0];return}
    (function step(){
      var s=list[i];
      el.textContent=s.slice(0,j);
      if(!del&&j===s.length){del=true;return setTimeout(step,1800)}
      if(del&&j===0){del=false;i=(i+1)%list.length}
      j+=del?-1:1;setTimeout(step,del?28:62);
    })();
  }

  /* ---------- nav, progress, scrollspy ---------- */
  var nav=$('header.nav'),prog=$('#progress'),lastY=0;
  function onScroll(){
    var y=w.scrollY,h=d.documentElement.scrollHeight-w.innerHeight;
    if(prog)prog.style.width=(h>0?y/h*100:0)+'%';
    nav.classList.toggle('stuck',y>30);
    nav.classList.toggle('hide',y>lastY&&y>400&&!B.classList.contains('open'));
    lastY=y;
    var tl=$('.tl');
    if(tl){var r=tl.getBoundingClientRect(),p=Math.min(1,Math.max(0,(w.innerHeight*.6-r.top)/r.height));tl.style.setProperty('--h',(p*100)+'%')}
  }
  w.addEventListener('scroll',onScroll,{passive:true});onScroll();
  var dots=$$('.dots a');
  if(dots.length){
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){dots.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{threshold:.4});
    dots.forEach(function(a){var s=$(a.getAttribute('href'));if(s)so.observe(s)});
  }
  var bg=$('.burger');if(bg)bg.addEventListener('click',function(){B.classList.toggle('open');bg.setAttribute('aria-expanded',B.classList.contains('open'))});
  $$('.drawer a').forEach(function(a){a.addEventListener('click',function(){B.classList.remove('open')})});

  /* ---------- page transition ---------- */
  var cur=$('#curtain');
  $$('a[href]').forEach(function(a){
    var h=a.getAttribute('href');
    if(!h||h.charAt(0)==='#'||a.target==='_blank'||/^(https?:|mailto:|tel:)/.test(h)&&h.indexOf(location.host)<0)return;
    a.addEventListener('click',function(e){
      if(e.metaKey||e.ctrlKey||e.shiftKey||reduce)return;
      if(a.pathname===location.pathname&&a.hash)return;
      e.preventDefault();cur.classList.add('on');B.classList.remove('open');
      setTimeout(function(){location.href=a.href},620);
    });
  });
  w.addEventListener('pageshow',function(e){if(e.persisted)cur.classList.remove('on')});

  /* ---------- custom cursor ---------- */
  if(fine&&!reduce){
    var c=$('.cur'),cd=$('.cur-dot'),x=0,y=0,cx=0,cy=0;
    w.addEventListener('mousemove',function(e){x=e.clientX;y=e.clientY;B.classList.add('has-cursor');cd.style.transform='translate('+x+'px,'+y+'px)'},{passive:true});
    (function f(){cx=lerp(cx,x,.16);cy=lerp(cy,y,.16);c.style.transform='translate('+cx+'px,'+cy+'px)';requestAnimationFrame(f)})();
    d.addEventListener('mouseover',function(e){c.classList.toggle('hov',!!e.target.closest('a,button,.chip,.card,.soc'))});
  }

  /* ---------- magnetic buttons ---------- */
  if(fine&&!reduce){
    $$('.btn,.soc').forEach(function(b){
      b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.28)+'px,'+((e.clientY-r.top-r.height/2)*.4)+'px)'});
      b.addEventListener('mouseleave',function(){b.style.transform=''});
    });
  }

  /* ---------- spotlight cards ---------- */
  $$('.card').forEach(function(c){c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px')})});

  /* ---------- 3D tilt portrait ---------- */
  var pt=$('.portrait');
  if(pt&&fine&&!reduce){
    var tl2=$('.tilt',pt);
    w.addEventListener('mousemove',function(e){
      var r=pt.getBoundingClientRect(),px=(e.clientX-(r.left+r.width/2))/w.innerWidth,py=(e.clientY-(r.top+r.height/2))/w.innerHeight;
      tl2.style.transform='rotateY('+(px*22)+'deg) rotateX('+(-py*16)+'deg)';
    },{passive:true});
  }

  /* ---------- scramble on hover (nav + chips) ---------- */
  var glyphs='∑∫π∞√∂ΩΔλθ≈≠±';
  $$('[data-scramble]').forEach(function(el){
    var orig=el.textContent;
    el.addEventListener('mouseenter',function(){
      if(reduce)return;var f=0;var id=setInterval(function(){
        el.textContent=orig.split('').map(function(ch,i){return i<f?ch:(ch===' '?' ':glyphs[Math.floor(Math.random()*glyphs.length)])}).join('');
        if(f++>=orig.length){clearInterval(id);el.textContent=orig}
      },28);
    });
  });

  /* ---------- mathematical field canvas ---------- */
  function field(cv,opt){
    if(!cv||reduce)return;
    var ctx=cv.getContext('2d'),W,H,dpr=Math.min(2,w.devicePixelRatio||1),mx=-999,my=-999,t=0,run=true;
    function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)}
    size();w.addEventListener('resize',size);
    cv.parentElement.addEventListener('mousemove',function(e){var r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top},{passive:true});
    new IntersectionObserver(function(es){run=es[0].isIntersecting;if(run)frame()}).observe(cv);
    var gap=opt&&opt.gap||44;
    function frame(){
      if(!run)return;t+=.012;ctx.clearRect(0,0,W,H);
      var cols=Math.ceil(W/gap)+1,rows=Math.ceil(H/gap)+1;
      for(var i=0;i<cols;i++)for(var j=0;j<rows;j++){
        var x=i*gap,y=j*gap;
        var wave=Math.sin(x*.012+t*1.4)*Math.cos(y*.014-t)*9;
        var dx=x-mx,dy=y-my,dist=Math.sqrt(dx*dx+dy*dy),push=dist<180?(1-dist/180)*26:0;
        var px=x+(dist>0?dx/dist*push:0),py=y+wave+(dist>0?dy/dist*push:0);
        var a=.16+Math.abs(wave)/9*.3+(push?push/26*.6:0);
        ctx.fillStyle='rgba(230,194,125,'+a.toFixed(3)+')';
        ctx.beginPath();ctx.arc(px,py,push?1.2+push/12:1.1,0,6.283);ctx.fill();
      }
      /* flowing curves */
      for(var k=0;k<3;k++){
        ctx.beginPath();ctx.lineWidth=1;ctx.strokeStyle='rgba('+(k==1?'94,234,212':'230,194,125')+','+(.12-k*.025)+')';
        for(var x2=0;x2<=W;x2+=6){
          var y2=H*(.5+k*.06)+Math.sin(x2*.006+t*(1+k*.4)+k)*H*.14+Math.sin(x2*.017-t*1.7)*H*.03;
          x2?ctx.lineTo(x2,y2):ctx.moveTo(x2,y2);
        }
        ctx.stroke();
      }
      requestAnimationFrame(frame);
    }
    frame();
  }
  field($('#field'));field($('.phero canvas'),{gap:56});

  /* ---------- print CV ---------- */
  $$('[data-print]').forEach(function(b){b.addEventListener('click',function(){w.print()})});

  /* ---------- konami-style easter egg: type "omega" ---------- */
  var buf='';w.addEventListener('keydown',function(e){buf=(buf+e.key).slice(-5).toLowerCase();if(buf==='omega'){w.open('https://omegaedu.tech','_blank','noopener')}});
})();
