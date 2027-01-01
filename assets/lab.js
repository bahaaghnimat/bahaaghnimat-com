/* Interactive Math Lab: Maple Worksheet Terminal + 2D/3D Mathematical Canvas Plotter */
(function(){
  'use strict';
  var d=document,w=window;
  var root=d.querySelector('[data-mathlab]');
  if(!root)return;
  var isAr=d.documentElement.lang==='ar';
  var cmdEl=root.querySelector('[data-mlab-cmd]');
  var outEl=root.querySelector('[data-mlab-out]');
  var cv=root.querySelector('[data-mlab-canvas]');
  var slider=root.querySelector('[data-mlab-range]');
  var pLabel=root.querySelector('[data-mlab-plabel]');
  var pVal=root.querySelector('[data-mlab-pval]');
  var hintEl=root.querySelector('[data-mlab-hint]');
  var findLink=root.querySelector('[data-mlab-find]');
  var tabs=Array.prototype.slice.call(root.querySelectorAll('[data-mlab-mode]'));
  var runBtn=root.querySelector('[data-mlab-run]');
  if(!cv||!slider)return;

  var MODES={
    wave:{
      min:0.5,max:4.5,step:0.1,val:1.8,
      pName:'k',
      q:'plot',
      hint:isAr?'حرّك المؤشر لتغيير تردد الموجة':'Slide k to modulate frequency',
      code:function(v){return 'f := x -> x * sin('+(+v).toFixed(1)+'*x):\nplot(f(x), x = -6..6, color = gold);'},
      out:function(v){return 'Plot2D: x * sin('+(+v).toFixed(1)+'*x) rendered on [-6, 6]'}
    },
    polar:{
      min:2,max:8,step:1,val:3,
      pName:'n',
      q:'polar plot',
      hint:isAr?'غيّر n لمشاهدة الوردة القطبية':'Adjust n for polar rose symmetry',
      code:function(v){var n=Math.round(v);return 'with(plots):\npolarplot(cos('+n+'*theta), theta = 0..2*Pi);'},
      out:function(v){var n=Math.round(v),petals=(n%2===0?n*2:n);return 'PolarPlot: cos('+n+'*theta) · '+petals+(isAr?' بتلة':' petals')}
    },
    surface3d:{
      min:0.8,max:3.2,step:0.1,val:1.7,
      pName:'a',
      q:'plot',
      hint:isAr?'اسحب الماوس أو الإصبع لتدوير المجسم 3D':'Drag canvas to orbit 3D surface',
      code:function(v){return 'plot3d(\n  sin('+(+v).toFixed(1)+'*sqrt(x^2 + y^2)),\n  x = -4..4, y = -4..4\n);'},
      out:function(v){return 'Surface3D: wireframe mesh 26×26 (a = '+(+v).toFixed(1)+')'}
    },
    taylor:{
      min:1,max:11,step:2,val:5,
      pName:'N',
      q:'taylor',
      hint:isAr?'ارفع رتبة تايلور N وشاهد التقارب':'Increase Taylor order N to converge',
      code:function(v){var n=Math.round(v);return 'taylor(sin(x), x = 0, '+(n+2)+');\nconvert(%, polynom);'},
      out:function(v){
        var n=Math.round(v),terms=[];
        for(var k=0;k<=(n-1)/2;k++){
          var p=2*k+1,f=1;for(var j=2;j<=p;j++)f*=j;
          var sign=k%2===0?'':' - ';
          terms.push((k>0?(k%2===0?' + ':sign):'')+(p===1?'x':'x^'+p+'/'+f));
        }
        return 'P_'+n+'(x) = '+terms.join('');
      }
    }
  };

  var curMode='polar';
  var paramVal=MODES[curMode].val;
  var ctx=cv.getContext('2d');
  var W=520,H=340,dpr=Math.min(2,w.devicePixelRatio||1);
  var rotY=0.65,rotX=0.52,dragging=false,lx=0,ly=0,tAnim=0,typeTimer=null,vis=true;

  function themeCols(){
    var st=getComputedStyle(d.documentElement);
    return {
      gold:st.getPropertyValue('--gold').trim()||'#e6c27d',
      teal:st.getPropertyValue('--teal').trim()||'#5eead4',
      ink:st.getPropertyValue('--ink').trim()||'#f4f0e8',
      mute:st.getPropertyValue('--mute').trim()||'#98a1b0',
      grid:d.documentElement.dataset.theme==='light'?'rgba(18,21,28,0.09)':'rgba(255,255,255,0.07)'
    };
  }

  function resize(){
    var r=cv.getBoundingClientRect();
    if(!r.width||!r.height)return;
    W=r.width;H=r.height;
    cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);
    ctx.setTransform(dpr,0,0,dpr,0,0);
  }
  resize();
  w.addEventListener('resize',resize);

  function renderText(animate){
    var m=MODES[curMode];
    var txt=m.code(paramVal);
    if(outEl)outEl.textContent=m.out(paramVal);
    if(pLabel)pLabel.textContent=m.pName;
    if(pVal)pVal.textContent=(m.step<1?(+paramVal).toFixed(1):Math.round(paramVal));
    if(hintEl)hintEl.textContent=m.hint;
    if(findLink){
      var base=isAr?'/bahaaghnimat-com/ar/math291/maple-commands':'/bahaaghnimat-com/math291/maple-commands';
      findLink.setAttribute('href',base+'?q='+encodeURIComponent(m.q));
    }
    if(typeTimer){clearInterval(typeTimer);typeTimer=null}
    if(!animate){cmdEl.textContent=txt;return}
    var i=0;cmdEl.textContent='';
    typeTimer=setInterval(function(){
      i+=2;cmdEl.textContent=txt.slice(0,i);
      if(i>=txt.length){clearInterval(typeTimer);typeTimer=null}
    },12);
  }

  function setMode(name,animate){
    curMode=name;
    var m=MODES[name];
    slider.min=m.min;slider.max=m.max;slider.step=m.step;slider.value=m.val;
    paramVal=m.val;
    tabs.forEach(function(t){
      var on=t.getAttribute('data-mlab-mode')===name;
      t.classList.toggle('act',on);
      t.setAttribute('aria-pressed',on?'true':'false');
    });
    cv.setAttribute('data-cursor',name==='surface3d'?(isAr?'اسحب':'Drag 3D'):(isAr?'تفاعل':'Plot'));
    renderText(animate);
  }

  tabs.forEach(function(t){
    t.addEventListener('click',function(){setMode(t.getAttribute('data-mlab-mode'),true)});
  });
  slider.addEventListener('input',function(){
    paramVal=parseFloat(slider.value);
    renderText(false);
  });
  if(runBtn)runBtn.addEventListener('click',function(){renderText(true)});

  /* 3D drag interaction */
  cv.addEventListener('pointerdown',function(e){dragging=true;lx=e.clientX;ly=e.clientY;if(cv.setPointerCapture)cv.setPointerCapture(e.pointerId)});
  w.addEventListener('pointermove',function(e){
    if(!dragging)return;
    rotY+=(e.clientX-lx)*0.01;
    rotX=Math.max(0.15,Math.min(1.35,rotX+(e.clientY-ly)*0.01));
    lx=e.clientX;ly=e.clientY;
  });
  w.addEventListener('pointerup',function(){dragging=false});

  if('IntersectionObserver' in w){
    new IntersectionObserver(function(es){vis=!!(es[0]&&es[0].isIntersecting)}).observe(cv);
  }

  function drawAxes(C){
    ctx.strokeStyle=C.grid;ctx.lineWidth=1;
    var cx=W/2,cy=H/2,step=40;
    for(var x=cx%step;x<W;x+=step){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke()}
    for(var y=cy%step;y<H;y+=step){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}
    ctx.strokeStyle=C.mute;ctx.globalAlpha=0.35;
    ctx.beginPath();ctx.moveTo(0,cy);ctx.lineTo(W,cy);ctx.moveTo(cx,0);ctx.lineTo(cx,H);ctx.stroke();
    ctx.globalAlpha=1;
  }

  function fact(n){var f=1;for(var i=2;i<=n;i++)f*=i;return f}
  function taylorSin(x,ord){
    var s=0;for(var k=0;k<=(ord-1)/2;k++){var p=2*k+1;s+=(k%2===0?1:-1)*Math.pow(x,p)/fact(p)}return s;
  }

  function frame(){
    requestAnimationFrame(frame);
    if(!vis||!W||!H)return;
    tAnim+=0.018;
    ctx.clearRect(0,0,W,H);
    var C=themeCols();

    if(curMode==='wave'){
      drawAxes(C);
      var k=paramVal,pad=24,ux=(W-pad*2)/12,sy=H*0.068;
      var grad=ctx.createLinearGradient(0,0,W,0);grad.addColorStop(0,C.teal);grad.addColorStop(0.5,C.gold);grad.addColorStop(1,C.teal);
      ctx.strokeStyle=grad;ctx.lineWidth=2.5;ctx.beginPath();
      for(var px=0;px<=W-pad*2;px+=3){
        var x=-6+(px/(W-pad*2))*12;
        var y=x*Math.sin(k*x+tAnim*0.45);
        var sx=pad+px,py=H/2-y*sy;
        px===0?ctx.moveTo(sx,py):ctx.lineTo(sx,py);
      }
      ctx.stroke();
      /* moving sample dot */
      var mx=-4.5+((tAnim*1.2)%9),my=mx*Math.sin(k*mx+tAnim*0.45);
      ctx.fillStyle=C.gold;ctx.beginPath();ctx.arc(pad+(mx+6)*ux,H/2-my*sy,5,0,6.283);ctx.fill();
    }else if(curMode==='polar'){
      drawAxes(C);
      var n=Math.round(paramVal),R=Math.min(W,H)*0.39,cx=W/2,cy=H/2;
      ctx.strokeStyle=C.grid;ctx.beginPath();ctx.arc(cx,cy,R,0,6.283);ctx.arc(cx,cy,R*0.5,0,6.283);ctx.stroke();
      var grad2=ctx.createLinearGradient(cx-R,cy-R,cx+R,cy+R);grad2.addColorStop(0,C.gold);grad2.addColorStop(1,C.teal);
      ctx.strokeStyle=grad2;ctx.lineWidth=2.4;ctx.beginPath();
      var maxT=Math.PI*2;
      for(var i=0;i<=360;i++){
        var th=(i/360)*maxT,r=R*Math.cos(n*th+tAnim*0.25);
        var px=cx+r*Math.cos(th),py=cy+r*Math.sin(th);
        i===0?ctx.moveTo(px,py):ctx.lineTo(px,py);
      }
      ctx.stroke();
      var tip=tAnim*0.8,tr=R*Math.cos(n*tip+tAnim*0.25);
      ctx.fillStyle=C.teal;ctx.beginPath();ctx.arc(cx+tr*Math.cos(tip),cy+tr*Math.sin(tip),5,0,6.283);ctx.fill();
    }else if(curMode==='taylor'){
      drawAxes(C);
      var ord=Math.round(paramVal),cx=W/2,cy=H/2,ux=W/9.5,uy=H*0.26;
      /* true sin(x) dashed */
      ctx.setLineDash([5,5]);ctx.strokeStyle=C.teal;ctx.lineWidth=1.8;ctx.beginPath();
      for(var i=0;i<=200;i++){
        var x=-4.4+(i/200)*8.8,y=Math.sin(x);
        var sx=cx+x*ux,sy=cy-y*uy;
        i===0?ctx.moveTo(sx,sy):ctx.lineTo(sx,sy);
      }
      ctx.stroke();ctx.setLineDash([]);
      /* taylor polynomial */
      ctx.strokeStyle=C.gold;ctx.lineWidth=2.8;ctx.beginPath();
      for(var i=0;i<=200;i++){
        var x=-4.4+(i/200)*8.8,y=taylorSin(x,ord);
        var sy=cy-Math.max(-2.2,Math.min(2.2,y))*uy,sx=cx+x*ux;
        i===0?ctx.moveTo(sx,sy):ctx.lineTo(sx,sy);
      }
      ctx.stroke();
      ctx.font='11px monospace';ctx.fillStyle=C.teal;ctx.fillText('sin(x)',14,22);
      ctx.fillStyle=C.gold;ctx.fillText('P_'+ord+'(x)',14,38);
    }else{
      if(!dragging)rotY+=0.005;
      var a=paramVal,N=24,lim=3.8,cx=W/2,cy=H*0.53,sc=Math.min(W,H)*0.115;
      var cyc=Math.cos(rotY),syc=Math.sin(rotY),cxc=Math.cos(rotX),sxc=Math.sin(rotX);
      var pts=[];
      for(var i=0;i<=N;i++){
        var row=[];
        for(var j=0;j<=N;j++){
          var x=-lim+(i/N)*lim*2,y=-lim+(j/N)*lim*2;
          var r=Math.sqrt(x*x+y*y);
          var z=Math.sin(a*r-tAnim*1.1)*Math.exp(-0.07*r*r)*1.5;
          var x1=x*cyc-y*syc,y1=x*syc+y*cyc;
          var depth=y1*cxc-z*sxc,up=z*cxc+y1*sxc;
          var fov=9.5/(9.5+depth*0.6);
          row.push([cx+x1*sc*fov,cy-up*sc*fov,z]);
        }
        pts.push(row);
      }
      ctx.lineWidth=1.1;
      for(var i=0;i<=N;i++){
        for(var j=0;j<N;j++){
          var p1=pts[i][j],p2=pts[i][j+1];
          ctx.strokeStyle=(p1[2]+p2[2])>0?C.gold:C.teal;
          ctx.globalAlpha=0.45+Math.min(0.45,Math.abs(p1[2])*0.35);
          ctx.beginPath();ctx.moveTo(p1[0],p1[1]);ctx.lineTo(p2[0],p2[1]);ctx.stroke();
        }
      }
      for(var j=0;j<=N;j++){
        for(var i=0;i<N;i++){
          var p1=pts[i][j],p2=pts[i+1][j];
          ctx.strokeStyle=(p1[2]+p2[2])>0?C.gold:C.teal;
          ctx.globalAlpha=0.35+Math.min(0.45,Math.abs(p1[2])*0.3);
          ctx.beginPath();ctx.moveTo(p1[0],p1[1]);ctx.lineTo(p2[0],p2[1]);ctx.stroke();
        }
      }
      ctx.globalAlpha=1;
    }
  }

  setMode('polar',false);
  frame();
})();
