/* Bahaa Ghnimat — motion engine v2 (GSAP + ScrollTrigger + SplitText + Lenis + WebGL) */
(function(){
  'use strict';
  var d=document,w=window,html=d.documentElement,B=d.body;
  var reduce=w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine=w.matchMedia('(hover:hover) and (pointer:fine)').matches;
  var $=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};
  var seen=false,fromTr=false;
  try{seen=!!sessionStorage.getItem('seen');fromTr=!!sessionStorage.getItem('tr')}catch(e){}

  function fail(e){if(w.console)console.error(e);html.classList.add('fail');B.classList.remove('loading','open');B.classList.add('ready');var l=$('#loader');if(l)l.style.display='none';var s=$('#shutter');if(s)s.style.display='none'}

  /* ---------- basics that never need GSAP ---------- */
  var burger=$('.burger');
  if(burger)burger.addEventListener('click',function(){B.classList.toggle('open');burger.setAttribute('aria-expanded',B.classList.contains('open'))});
  $$('.drawer a').forEach(function(a){a.addEventListener('click',function(){B.classList.remove('open')})});
  $$('[data-print]').forEach(function(b){b.addEventListener('click',function(){w.print()})});
  var nav=$('header.nav');
  w.addEventListener('scroll',function(){nav.classList.toggle('stuck',w.scrollY>30)},{passive:true});

  /* ---------- circular view-transition theme toggle ---------- */
  function setThemeColor(th){
    var m=d.querySelector('meta[name="theme-color"]');
    if(m)m.setAttribute('content',th==='light'?'#f6f2ea':'#06080c');
  }
  function flipTheme(btn){
    var cur=html.dataset.theme==='light'?'light':'dark';
    var nxt=cur==='light'?'dark':'light';
    var apply=function(){
      if(nxt==='light')html.dataset.theme='light';else delete html.dataset.theme;
      setThemeColor(nxt);
      try{localStorage.setItem('theme',nxt)}catch(e){}
      w.dispatchEvent(new CustomEvent('themechange',{detail:nxt}));
    };
    if(!d.startViewTransition||reduce||!btn){apply();return}
    var r=btn.getBoundingClientRect();
    var x=r.left+r.width/2,y=r.top+r.height/2;
    var endR=Math.hypot(Math.max(x,w.innerWidth-x),Math.max(y,w.innerHeight-y));
    var vt=d.startViewTransition(apply);
    if(vt&&vt.ready)vt.ready.then(function(){
      html.animate(
        {clipPath:['circle(0px at '+x+'px '+y+'px)','circle('+endR+'px at '+x+'px '+y+'px)']},
        {duration:650,easing:'cubic-bezier(.16,1,.3,1)',pseudoElement:'::view-transition-new(root)'}
      );
    }).catch(function(){});
  }
  $$('[data-theme-toggle]').forEach(function(b){
    b.addEventListener('click',function(){flipTheme(b);pingSfx(520,.04)});
  });

  /* ---------- optional subtle WebAudio SFX (OFF by default) ---------- */
  var sfxOn=false,ac=null;
  try{sfxOn=localStorage.getItem('bg_sfx')==='1'}catch(e){}
  function syncSfxUI(){$$('[data-sound-toggle]').forEach(function(b){b.classList.toggle('on',sfxOn);b.setAttribute('aria-pressed',sfxOn?'true':'false')})}
  function pingSfx(freq,dur){
    if(!sfxOn||reduce)return;
    try{
      var AC=w.AudioContext||w.webkitAudioContext;if(!AC)return;
      if(!ac)ac=new AC();if(ac.state==='suspended')ac.resume();
      var o=ac.createOscillator(),g=ac.createGain();
      o.type='sine';o.frequency.setValueAtTime(freq||440,ac.currentTime);
      g.gain.setValueAtTime(0.035,ac.currentTime);
      g.gain.exponentialRampToValueAtTime(0.0001,ac.currentTime+(dur||0.09));
      o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+(dur||0.09));
    }catch(e){}
  }
  $$('[data-sound-toggle]').forEach(function(b){
    b.addEventListener('click',function(){
      sfxOn=!sfxOn;try{localStorage.setItem('bg_sfx',sfxOn?'1':'0')}catch(e){}
      syncSfxUI();if(sfxOn)pingSfx(660,.12);
    });
  });
  syncSfxUI();
  d.addEventListener('click',function(e){if(e.target.closest('.btn,.fpill,.tb-tab,.mlab-tab'))pingSfx(587,.06)});

  /* ---------- easter eggs (type "omega" or "pi" outside inputs) ---------- */
  function piRain(){
    var syms=['π','∑','∫','∞','Ω','Δ','θ'],box=d.createElement('div');
    box.style.cssText='position:fixed;inset:0;z-index:390;pointer-events:none;overflow:hidden';
    B.appendChild(box);
    for(var i=0;i<26;i++){
      var sp=d.createElement('span');sp.textContent=syms[i%syms.length];
      var left=Math.random()*96,dur=1.8+Math.random()*1.4,del=Math.random()*.5;
      sp.style.cssText='position:absolute;top:-40px;left:'+left+'vw;font-family:var(--display);font-style:italic;font-size:'+(22+Math.random()*28)+'px;color:'+(i%3===0?'var(--teal)':'var(--gold)')+';opacity:.85;transition:transform '+dur+'s cubic-bezier(.2,.7,.3,1) '+del+'s,opacity '+dur+'s ease '+del+'s';
      box.appendChild(sp);
      (function(el){requestAnimationFrame(function(){requestAnimationFrame(function(){el.style.transform='translateY('+(w.innerHeight+90)+'px) rotate('+(Math.random()*90-45)+'deg)';el.style.opacity='0'})})})(sp);
    }
    setTimeout(function(){box.remove()},3800);
  }
  var buf='';
  w.addEventListener('keydown',function(e){
    var tag=(e.target&&e.target.tagName)||'';
    if(/INPUT|TEXTAREA|SELECT/.test(tag))return;
    buf=(buf+(e.key||'')).slice(-5).toLowerCase();
    if(buf==='omega'){w.open('https://omegaedu.tech','_blank','noopener');buf=''}
    else if(buf.slice(-2)==='pi'){piRain();pingSfx(784,.16);buf=''}
  });

  if(reduce||!w.gsap||!w.ScrollTrigger){
    html.classList.add('fail');B.classList.remove('loading');B.classList.add('ready');var l0=$('#loader');if(l0)l0.style.display='none';var s0=$('#shutter');if(s0)s0.style.display='none';
    try{sessionStorage.setItem('seen','1');sessionStorage.removeItem('tr')}catch(e){}
    return;
  }
  try{init()}catch(e){fail(e)}

  function init(){
    gsap.registerPlugin(ScrollTrigger,SplitText);
    gsap.defaults({ease:'expo.out'});
    var lerp=gsap.utils.interpolate,clamp=gsap.utils.clamp;

    /* ---------- smooth scroll ---------- */
    var lenis=null,vel=0;
    if(w.Lenis){
      lenis=new Lenis({lerp:.085,wheelMultiplier:.95,smoothWheel:true});
      lenis.on('scroll',function(e){ScrollTrigger.update();vel=e.velocity||0});
      gsap.ticker.add(function(t){lenis.raf(t*1000)});
      gsap.ticker.lagSmoothing(0);
      lenis.stop();
    }
    $$('a[href^="#"]').forEach(function(a){
      a.addEventListener('click',function(e){
        var id=a.getAttribute('href');if(id.length<2)return;var t=$(id);if(!t)return;e.preventDefault();
        if(lenis)lenis.scrollTo(t,{offset:-10,duration:1.6,easing:function(x){return 1-Math.pow(1-x,4)}});else t.scrollIntoView({behavior:'smooth'});
      });
    });

    /* ---------- roll-text on buttons and nav links ---------- */
    $$('.btn,.menu a.l').forEach(function(el){
      var nodes=Array.prototype.filter.call(el.childNodes,function(n){return n.nodeType===3&&n.textContent.trim()});
      nodes.forEach(function(n){
        var t=n.textContent.trim(),s=d.createElement('span');s.className='bt';
        s.innerHTML='<span>'+t+'</span><span aria-hidden="true">'+t+'</span>';
        el.replaceChild(s,n);
      });
    });

    /* ---------- nav pill ---------- */
    var menu=$('.menu');
    if(menu&&fine){
      var pill=d.createElement('span');pill.className='pill';menu.insertBefore(pill,menu.firstChild);
      var mv=function(el,show){var r=el.getBoundingClientRect(),m=menu.getBoundingClientRect();gsap.to(pill,{x:r.left-m.left,width:r.width,opacity:show?1:0,duration:show?.6:.4,overwrite:'auto'})};
      $$('.menu>li>a.l').forEach(function(a){a.addEventListener('mouseenter',function(){mv(a,true)})});
      menu.addEventListener('mouseleave',function(){gsap.to(pill,{opacity:0,duration:.4})});
    }

    /* ---------- cursor with contextual labels ---------- */
    if(fine){
      var c=$('.cur'),cd=$('.cur-dot'),lb=d.createElement('span');c.appendChild(lb);
      var cx=gsap.quickTo(c,'x',{duration:.5,ease:'power3'}),cy=gsap.quickTo(c,'y',{duration:.5,ease:'power3'});
      var dx=gsap.quickTo(cd,'x',{duration:.08}),dy=gsap.quickTo(cd,'y',{duration:.08});
      w.addEventListener('mousemove',function(e){B.classList.add('has-cursor');cx(e.clientX);cy(e.clientY);dx(e.clientX);dy(e.clientY)},{passive:true});
      d.addEventListener('mouseover',function(e){
        var t=e.target.closest('[data-cursor]'),h=e.target.closest('a,button,.chip,.card,.soc,.feat');
        c.classList.toggle('lbl',!!t);c.classList.toggle('hov',!t&&!!h);lb.textContent=t?t.getAttribute('data-cursor'):'';
      });
    }

    /* ---------- magnetic ---------- */
    if(fine){
      $$('.btn,.soc,.logo').forEach(function(b){
        var qx=gsap.quickTo(b,'x',{duration:.7,ease:'elastic.out(1,.5)'}),qy=gsap.quickTo(b,'y',{duration:.7,ease:'elastic.out(1,.5)'});
        b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();qx((e.clientX-r.left-r.width/2)*.3);qy((e.clientY-r.top-r.height/2)*.4)});
        b.addEventListener('mouseleave',function(){qx(0);qy(0)});
      });
    }
    $$('.card').forEach(function(c){c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px')})});

    /* ---------- scroll progress + nav ---------- */
    gsap.to('#progress',{scaleX:1,ease:'none',scrollTrigger:{start:0,end:'max',scrub:.3}});
    ScrollTrigger.create({start:0,end:'max',onUpdate:function(s){
      nav.style.transform=(s.direction===1&&s.scroll()>500&&!B.classList.contains('open'))?'translateY(-100%)':'translateY(0)';
      nav.style.transition='transform .6s cubic-bezier(.16,1,.3,1),background .5s,backdrop-filter .5s,border-color .5s';
    }});

    /* ---------- section dots ---------- */
    var dots=$$('.dots a');
    dots.forEach(function(a){var s=$(a.getAttribute('href'));if(s)ScrollTrigger.create({trigger:s,start:'top 55%',end:'bottom 55%',onToggle:function(self){if(self.isActive)dots.forEach(function(x){x.classList.toggle('on',x===a)})}})});

    /* ---------- page transitions (shutter) ---------- */
    var sh=$('#shutter'),cols=sh?$$('i',sh):[],shl=sh?$('.sh',sh):null,busy=false;
    function shutterIn(){ // after arriving
      if(!sh)return Promise.resolve();
      return new Promise(function(res){
        gsap.set(cols,{scaleY:1,transformOrigin:'top'});
        var tl=gsap.timeline({onComplete:function(){sh.classList.remove('on');html.classList.remove('tr-in');gsap.set(cols,{clearProps:'all'});res()}});
        tl.to(shl,{opacity:0,y:-30,duration:.5,ease:'power2.in'},.15).to(cols,{scaleY:0,duration:.9,stagger:{each:.06,from:'end'},ease:'expo.inOut'},.3);
      });
    }
    function go(url,label){
      if(busy)return;busy=true;
      try{sessionStorage.setItem('tr','1');sessionStorage.setItem('trl',label)}catch(e){}
      shl.innerHTML=label;sh.classList.add('on');gsap.set(shl,{opacity:0,y:30});
      gsap.set(cols,{scaleY:0,transformOrigin:'bottom'});
      gsap.timeline({onComplete:function(){location.href=url}})
        .to(cols,{scaleY:1,duration:.75,stagger:{each:.06,from:'start'},ease:'expo.inOut'})
        .to(shl,{opacity:1,y:0,duration:.6},'-=.35');
    }
    $$('a[href]').forEach(function(a){
      var h=a.getAttribute('href');
      if(!h||h.charAt(0)==='#'||a.target==='_blank'||/^(mailto:|tel:)/.test(h))return;
      if(/^https?:/.test(h)&&a.host!==location.host)return;
      a.addEventListener('click',function(e){
        if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;
        if(a.pathname===location.pathname&&a.hash)return;
        e.preventDefault();B.classList.remove('open');
        var lab=(a.getAttribute('data-label')||(a.querySelector('.bt')?a.querySelector('.bt>span').textContent:a.textContent)).trim().replace(/\s+/g,' ');
        if(a.classList.contains('logo')||lab.length>26)lab='Bahaa <em>Ghnimat</em>';
        go(a.href,lab);
      });
    });
    w.addEventListener('pageshow',function(e){if(e.persisted){busy=false;sh.classList.remove('on');gsap.set(cols,{scaleY:0});if(lenis)lenis.start()}});

    /* ---------- hero WebGL ---------- */
    glHero($('#gl'));
    field($('.phero canvas'));

    /* ---------- build splits (after fonts) ---------- */
    var heroName=$('.hero-name'),nameChars=[],nameSplits=[],isRtl=html.dir==='rtl';
    function prepareHero(){
      if(heroName){
        $$('.n1,.n2',heroName).forEach(function(el){
          var mode=isRtl?'words':'chars';
          var sp=SplitText.create(el,{type:mode,mask:mode,charsClass:'ch',wordsClass:'ch'});
          nameChars.push(isRtl?sp.words:sp.chars);nameSplits.push(sp);
          gsap.set(isRtl?sp.words:sp.chars,{yPercent:120,rotate:isRtl?0:7});
        });
      }
    }
    function prepareRest(){
      $$('.st').forEach(function(el){
        if(el.closest('.hero'))return;
        SplitText.create(el,{type:'lines',mask:'lines',linesClass:'ln',autoSplit:true,onSplit:function(self){
          gsap.set(el,{visibility:'visible'});
          return gsap.from(self.lines,{yPercent:115,duration:1.3,stagger:.1,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 88%',once:true}});
        }});
      });
      /* scrubbed statement */
      $$('.stm').forEach(function(el){
        var sp=SplitText.create(el,{type:'words',wordsClass:'w'});
        gsap.set(el,{visibility:'visible'});
        gsap.to(sp.words,{opacity:1,stagger:.12,ease:'none',scrollTrigger:{trigger:el,start:'top 78%',end:'bottom 55%',scrub:.6}});
      });
    }

    /* ---------- reveals ---------- */
    function scrollFx(){
      ScrollTrigger.batch('.rv',{start:'top 90%',once:true,onEnter:function(els){
        els.forEach(function(e){e.classList.add('in')});
        gsap.fromTo(els,{y:60,opacity:0},{y:0,opacity:1,duration:1.3,stagger:.1,ease:'expo.out',overwrite:true,clearProps:'transform'});
      }});
      /* counters */
      $$('[data-count]').forEach(function(el){
        var to=parseFloat(el.dataset.count),o={v:0},tn=el.firstChild;
        ScrollTrigger.create({trigger:el,start:'top 88%',once:true,onEnter:function(){gsap.to(o,{v:to,duration:2.2,ease:'power3.out',onUpdate:function(){tn.nodeValue=Math.round(o.v)}})}});
      });
      /* timeline */
      var tl=$('.tl');
      if(tl){
        gsap.to('.tl .fill',{scaleY:1,ease:'none',scrollTrigger:{trigger:tl,start:'top 62%',end:'bottom 62%',scrub:.5}});
        $$('.job').forEach(function(j){ScrollTrigger.create({trigger:j,start:'top 66%',onEnter:function(){j.classList.add('in')}})});
      }
      /* omega */
      if($('#omega')){
        gsap.fromTo('.bigO',{rotation:-24,scale:.7,y:120},{rotation:0,scale:1,y:0,ease:'none',scrollTrigger:{trigger:'#omega',start:'top bottom',end:'center 55%',scrub:1}});
        gsap.fromTo('.omega-bg',{xPercent:0},{xPercent:isRtl?35:-45,ease:'none',scrollTrigger:{trigger:'#omega',start:'top bottom',end:'bottom top',scrub:1}});
        var bo=$('.bigO');
        if(fine)$('#omega').addEventListener('mousemove',function(e){var r=bo.getBoundingClientRect();gsap.to(bo,{rotateY:(e.clientX-r.left-r.width/2)/40,rotateX:-(e.clientY-r.top-r.height/2)/40,transformPerspective:900,duration:1})});
      }
      /* gallery parallax */
      $$('.shot img').forEach(function(im){gsap.fromTo(im,{yPercent:-8},{yPercent:8,ease:'none',scrollTrigger:{trigger:im.parentNode,start:'top bottom',end:'bottom top',scrub:true}})});
      /* giant footer name */
      var g=$('.giant');
      if(g)gsap.fromTo(g,{xPercent:isRtl?-12:12},{xPercent:isRtl?14:-14,ease:'none',scrollTrigger:{trigger:g,start:'top bottom',end:'bottom top',scrub:1}});
      /* headings in cta etc. get small float */
      $$('.lab .n').forEach(function(n){gsap.fromTo(n,{yPercent:30},{yPercent:-10,ease:'none',scrollTrigger:{trigger:n,start:'top bottom',end:'bottom top',scrub:true}})});
      /* velocity marquee */
      var tr=$('.marq .tr');
      if(tr){
        tr.innerHTML+=tr.innerHTML;
        var base=gsap.to(tr,{xPercent:-50,duration:42,ease:'none',repeat:-1}),dir=1;
        gsap.ticker.add(function(){var k=1+Math.min(6,Math.abs(vel)*.35);if(vel>.1)dir=1;else if(vel<-.1)dir=-1;base.timeScale(gsap.utils.interpolate(base.timeScale(),dir*k,.08))});
      }
      /* certs drag */
      var cs=$('.certs');
      if(cs){
        var down=false,sx=0,sl=0,moved=0;
        cs.setAttribute('data-cursor',isRtl?'اسحب':'Drag');
        cs.addEventListener('pointerdown',function(e){down=true;moved=0;sx=e.clientX;sl=cs.scrollLeft;cs.classList.add('drag')});
        w.addEventListener('pointermove',function(e){if(!down)return;moved=Math.abs(e.clientX-sx);cs.scrollLeft=sl-(e.clientX-sx)});
        w.addEventListener('pointerup',function(){down=false;cs.classList.remove('drag')});
        cs.addEventListener('wheel',function(e){if(Math.abs(e.deltaX)>Math.abs(e.deltaY))e.stopPropagation()},{passive:true});
      }
    }

    /* ---------- hero scroll parallax ---------- */
    function heroScroll(){
      if(!heroName)return;
      var st={trigger:'.hero',start:'top top',end:'bottom top',scrub:true};
      gsap.to('.hero-name .n1',{xPercent:isRtl?14:-14,ease:'none',scrollTrigger:st});
      gsap.to('.hero-name .n2',{xPercent:isRtl?-14:14,ease:'none',scrollTrigger:st});
      gsap.to('.hero-fig',{yPercent:9,scale:1.04,ease:'none',scrollTrigger:st});
      gsap.to('.hero-l,.hero-r',{yPercent:-30,opacity:0,ease:'none',scrollTrigger:{trigger:'.hero',start:'30% top',end:'bottom top',scrub:true}});
      if(fine){
        var me=$('.hero-fig img.me'),qrx=gsap.quickTo(me,'rotationY',{duration:1.2}),qry=gsap.quickTo(me,'rotationX',{duration:1.2});
        gsap.set(me,{transformPerspective:1000});
        var qx=gsap.quickTo('.hero-name .n1','x',{duration:1.4}),qx2=gsap.quickTo('.hero-name .n2','x',{duration:1.4});
        $('.hero').addEventListener('mousemove',function(e){
          var nx=e.clientX/w.innerWidth-.5,ny=e.clientY/w.innerHeight-.5;
          qrx(nx*10);qry(-ny*6);qx(nx*(isRtl?34:-34));qx2(nx*(isRtl?-34:34));
        });
      }
    }

    /* ---------- role typewriter ---------- */
    function roleLoop(){
      var el=$('#role .t');if(!el)return;
      var list=JSON.parse($('#role').dataset.roles),i=0,j=0,del=false;
      (function step(){
        var s=list[i];el.textContent=s.slice(0,j);
        if(!del&&j===s.length){del=true;return setTimeout(step,1900)}
        if(del&&j===0){del=false;i=(i+1)%list.length}
        j+=del?-1:1;setTimeout(step,del?24:58);
      })();
    }

    /* ---------- hero intro ---------- */
    function intro(){
      B.classList.remove('loading');B.classList.add('ready');if(lenis)lenis.start();
      gsap.set('[data-hi]',{visibility:'visible'});
      var tl=gsap.timeline({defaults:{ease:'expo.out'}});
      tl.from(nav,{yPercent:-100,duration:1.2},0);
      if(heroName){
        nameChars.forEach(function(ch,i){tl.to(ch,{yPercent:0,rotate:0,duration:1.5,stagger:.05},.1+i*.18)});
        tl.fromTo('.hero-fig',{clipPath:'circle(0% at 50% 65%)'},{clipPath:'circle(150% at 50% 65%)',duration:1.9,ease:'expo.inOut',clearProps:'clipPath'},0)
          .from('.hero-fig img.me',{scale:1.35,yPercent:6,duration:2.2},0)
          .from('.hero-fig .disc',{scale:.4,opacity:0,duration:2},.2)
          .from('.hero-fig .ringline',{scale:.6,opacity:0,duration:2},.3)
          .from('.hero-fig .sym',{scale:0,rotate:-90,opacity:0,stagger:.12,duration:1.4,ease:'back.out(2)'},.9)
          .from('.hero [data-hi].hi',{y:44,opacity:0,stagger:.1,duration:1.3},.7)
          .from('.scroll-cue',{opacity:0,duration:1},1.6);
        gsap.to('.hero-fig .sym',{y:-14,rotate:8,duration:3.2,ease:'sine.inOut',yoyo:true,repeat:-1,stagger:{each:.5,from:'random'}});
        setTimeout(roleLoop,900);
      }
      setTimeout(function(){prepareRest();scrollFx();ScrollTrigger.refresh()},heroName?900:250);
      tl.eventCallback('onComplete',function(){nameSplits.forEach(function(sp){sp.revert()})});
    }

    /* ---------- boot ---------- */
    var imgs=$$('.hero-fig img.me').map(function(im){return im.decode?im.decode().catch(function(){}):Promise.resolve()});
    var ready=Promise.all([d.fonts&&d.fonts.ready?d.fonts.ready:Promise.resolve()].concat(imgs));
    var hard=new Promise(function(r){setTimeout(r,5000)});

    function start(){
      prepareHero();heroScroll();
      var loader=$('#loader');
      if(loader&&!seen&&!fromTr){
        var pct=$('.pct span',loader),bar=$('.bar i',loader),paths=$$('.lp,.lg-line',loader),dom=$('.dom',loader);
        var show=function(v){pct.textContent=Math.round(v);bar.style.transform='scaleX('+v/100+')'};
        paths.forEach(function(p){var L=1500;try{L=p.getTotalLength()}catch(e){}p.style.strokeDasharray=L;p.style.strokeDashoffset=L});
        dom.innerHTML=dom.dataset.t.split('').map(function(ch){return '<span'+(ch==='.'?' class="dot"':'')+'>'+ch+'</span>'}).join('');
        var domCh=$$('span',dom);gsap.set(domCh,{opacity:0,y:10});
        var draw=gsap.timeline({onUpdate:function(){show(draw.progress()*96)}});
        draw.to(loader.querySelectorAll('.lp'),{strokeDashoffset:0,duration:1.35,stagger:.085,ease:'power2.inOut'})
            .to(loader.querySelector('.lg-line'),{strokeDashoffset:0,duration:1.1,ease:'power2.inOut'},'-=1.2')
            .to(loader.querySelectorAll('.lp'),{fillOpacity:1,duration:.9,stagger:.04,ease:'power1.out'},'-=.55')
            .to(loader.querySelectorAll('.lp'),{strokeOpacity:0,duration:.8},'<')
            .to(domCh,{opacity:1,y:0,duration:.6,stagger:.035,ease:'expo.out'},'-=.55');
        var finished=false,drawn=false,ok=false;
        var finish=function(){
          if(finished)return;finished=true;
          var o={v:draw.progress()*96};
          gsap.to(o,{v:100,duration:.4,ease:'none',onUpdate:function(){show(o.v)},onComplete:function(){
            var out=gsap.timeline({onComplete:function(){loader.style.display='none';try{sessionStorage.setItem('seen','1')}catch(e){}}});
            out.to('.lock',{scale:.9,opacity:0,y:-36,duration:.75,ease:'power3.in'})
               .to('.tag,.pct,.glow',{opacity:0,duration:.5},'<')
               .to('#loader .top',{yPercent:-101,duration:1.25,ease:'expo.inOut'},'-=.15')
               .to('#loader .bot',{yPercent:101,duration:1.25,ease:'expo.inOut'},'<')
               .add(intro,'-=.9');
          }});
        };
        draw.eventCallback('onComplete',function(){drawn=true;setTimeout(function(){if(ok)finish()},350)});
        Promise.race([ready,hard]).then(function(){ok=true;if(drawn)finish()});
      }else{
        var l=$('#loader');if(l)l.style.display='none';
        if(fromTr){
          try{sessionStorage.removeItem('tr')}catch(e){}
          Promise.race([ready,hard]).then(function(){shutterIn().then(function(){});setTimeout(intro,380)});
        }else{Promise.race([ready,hard]).then(intro)}
      }
    }
    start();
  }

  /* =========================================================
     Hero shader: domain-warped fbm, theme-aware (Obsidian / Ivory)
     ========================================================= */
  function glHero(cv){
    if(!cv)return;
    var gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'});
    if(!gl){cv.style.display='none';return}
    var vs='attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
    var fs='precision mediump float;uniform vec2 r;uniform float t;uniform vec2 m;uniform float th;'+
    'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}'+
    'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}'+
    'float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}'+
    'void main(){vec2 uv=gl_FragCoord.xy/r;vec2 p=(gl_FragCoord.xy-.5*r)/r.y;vec2 mm=(m*r-.5*r)/r.y;float d=length(p-mm);'+
    'vec2 q=vec2(fbm(p*1.5+t*.04),fbm(p*1.5+vec2(5.2,1.3)-t*.035));'+
    'vec2 w=vec2(fbm(p*2.+q*2.4+t*.05),fbm(p*2.+q*2.4+vec2(8.3,2.8)));'+
    'float f=fbm(p*1.7+w*1.7+(p-mm)*exp(-d*3.2)*.6);'+
    'vec3 colD=vec3(.022,.028,.043)+vec3(.90,.76,.49)*smoothstep(.42,.95,f)*.20+vec3(.37,.92,.83)*smoothstep(.5,1.,w.x)*.09;'+
    'colD+=vec3(.90,.76,.49)*exp(-d*3.6)*.13;colD*=1.-.6*length(uv-.5);'+
    'vec3 colL=mix(vec3(.965,.949,.918),vec3(.90,.81,.64),smoothstep(.42,.95,f)*.30);'+
    'colL=mix(colL,vec3(.82,.91,.89),smoothstep(.52,1.,w.x)*.20);'+
    'colL=mix(colL,vec3(.99,.975,.93),exp(-d*3.2)*.22);'+
    'gl_FragColor=vec4(mix(colD,colL,th),1.);}';
    function sh(type,src){var s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return s}
    var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
    if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){cv.style.display='none';return}
    gl.useProgram(pr);
    var b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
    var loc=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
    var ur=gl.getUniformLocation(pr,'r'),ut=gl.getUniformLocation(pr,'t'),um=gl.getUniformLocation(pr,'m'),uth=gl.getUniformLocation(pr,'th');
    var scale=.5,mx=.62,my=.55,tx=.62,ty=.55,run=true,thCur=html.dataset.theme==='light'?1:0;
    function size(){var r=cv.getBoundingClientRect();cv.width=Math.max(2,r.width*scale);cv.height=Math.max(2,r.height*scale);gl.viewport(0,0,cv.width,cv.height)}
    size();w.addEventListener('resize',size);
    w.addEventListener('mousemove',function(e){var r=cv.getBoundingClientRect();tx=(e.clientX-r.left)/r.width;ty=1-(e.clientY-r.top)/r.height},{passive:true});
    new IntersectionObserver(function(es){run=es[0].isIntersecting}).observe(cv);
    var t0=performance.now();
    function drawGl(){
      gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,(performance.now()-t0)/1000);gl.uniform2f(um,mx,my);gl.uniform1f(uth,thCur);
      gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
    }
    w.addEventListener('themechange',function(){thCur=html.dataset.theme==='light'?1:0;drawGl()});
    drawGl();
    gsap.ticker.add(function(){
      if(!run)return;
      thCur=html.dataset.theme==='light'?1:0;
      mx+=(tx-mx)*.06;my+=(ty-my)*.06;
      drawGl();
    });
  }

  /* inner-page dot field */
  function field(cv){
    if(!cv)return;
    var ctx=cv.getContext('2d'),W,H,dpr=Math.min(2,w.devicePixelRatio||1),mx=-999,my=-999,t=0,run=true,gap=56;
    function size(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)}
    size();w.addEventListener('resize',size);
    cv.parentElement.addEventListener('mousemove',function(e){var r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top},{passive:true});
    new IntersectionObserver(function(es){run=es[0].isIntersecting}).observe(cv);
    gsap.ticker.add(function(){
      if(!run)return;t+=.012;ctx.clearRect(0,0,W,H);
      var light=html.dataset.theme==='light',gRGB=light?'154,107,31':'230,194,125',tRGB=light?'15,118,110':'94,234,212';
      var cols=Math.ceil(W/gap)+1,rows=Math.ceil(H/gap)+1;
      for(var i=0;i<cols;i++)for(var j=0;j<rows;j++){
        var x=i*gap,y=j*gap,wave=Math.sin(x*.012+t*1.4)*Math.cos(y*.014-t)*9;
        var dx=x-mx,dy=y-my,dist=Math.sqrt(dx*dx+dy*dy),push=dist<200?(1-dist/200)*30:0;
        var px=x+(dist>0?dx/dist*push:0),py=y+wave+(dist>0?dy/dist*push:0);
        ctx.fillStyle='rgba('+gRGB+','+(.16+Math.abs(wave)/9*.3+(push?push/30*.6:0)).toFixed(3)+')';
        ctx.beginPath();ctx.arc(px,py,push?1.2+push/12:1.1,0,6.283);ctx.fill();
      }
      for(var k=0;k<3;k++){
        ctx.beginPath();ctx.lineWidth=1;ctx.strokeStyle='rgba('+(k==1?tRGB:gRGB)+','+(.14-k*.025)+')';
        for(var x2=0;x2<=W;x2+=6){var y2=H*(.5+k*.06)+Math.sin(x2*.006+t*(1+k*.4)+k)*H*.14+Math.sin(x2*.017-t*1.7)*H*.03;x2?ctx.lineTo(x2,y2):ctx.moveTo(x2,y2)}
        ctx.stroke();
      }
    });
  }
})();
