/* Shared language switch. English copy lives in the HTML; each page passes its Ukrainian copy.
   data-t   -> textContent      data-h -> innerHTML (static copy only)
   data-tp  -> placeholder      data-ta -> aria-label */
window.Site=(function(){
  var lang="en",UK={},EN={},TITLE={},subs=[],els=[];
  function pick(k){return lang==="uk"&&UK[k]!=null?UK[k]:EN[k]}
  function apply(l){
    lang=l;
    document.documentElement.lang=l;
    if(TITLE[l])document.title=TITLE[l];
    els.forEach(function(e){
      var k=e.dataset.t||e.dataset.h||e.dataset.tp||e.dataset.ta,v=pick(k);if(v==null)return;
      if(e.dataset.t)e.textContent=v;else if(e.dataset.h)e.innerHTML=v;else if(e.dataset.tp)e.placeholder=v;else e.setAttribute("aria-label",v);
    });
    document.querySelectorAll("[data-lang]").forEach(function(b){b.setAttribute("aria-pressed",String(b.dataset.lang===l))});
    try{localStorage.setItem("rt-lang",l)}catch(e){}
    subs.forEach(function(f){f(l)});
  }
  function init(o){
    UK=o.uk||{};TITLE=o.title||{};
    els=[].slice.call(document.querySelectorAll("[data-t],[data-h],[data-tp],[data-ta]"));
    els.forEach(function(e){
      if(e.dataset.t)EN[e.dataset.t]=e.textContent;
      else if(e.dataset.h)EN[e.dataset.h]=e.innerHTML;
      else if(e.dataset.tp)EN[e.dataset.tp]=e.placeholder;
      else EN[e.dataset.ta]=e.getAttribute("aria-label");
    });
    document.querySelectorAll("[data-lang]").forEach(function(b){b.addEventListener("click",function(){apply(b.dataset.lang)})});
    var nav=(navigator.language||"").toLowerCase(),start=nav.indexOf("uk")===0||nav.indexOf("ru")===0?"uk":"en";
    try{start=localStorage.getItem("rt-lang")||start}catch(e){}
    apply(start);
  }
  return{init:init,on:function(f){subs.push(f);f(lang)},get lang(){return lang}};
})();

/* Logo per language, phone menu, healthcare-professional confirmation. */
(function(){
  Site.on(function(l){
    document.querySelectorAll("img[data-logo]").forEach(function(i){i.src=l==="uk"?"brand/logo-ua.svg":"brand/logo.svg";i.alt=l==="uk"?"Єзрет":"Yezret"});
  });
  var btn=document.getElementById("menuBtn"),sheet=document.getElementById("sheet");
  if(btn&&sheet){
    var set=function(o){if(o){var n=document.querySelector(".gnav");sheet.style.top=Math.max(0,n.getBoundingClientRect().bottom)+"px"}btn.setAttribute("aria-expanded",String(o));sheet.classList.toggle("on",o)};
    btn.addEventListener("click",function(){set(btn.getAttribute("aria-expanded")!=="true")});
    sheet.addEventListener("click",function(e){if(e.target.closest("a"))set(false)});
    document.addEventListener("keydown",function(e){if(e.key==="Escape")set(false)});
  }
  var gate=document.getElementById("gate");
  if(gate){
    var ok=false;try{ok=localStorage.getItem("yz-hcp")==="1"}catch(e){}
    var rest=function(v){[].forEach.call(document.body.children,function(e){if(e!==gate&&e.tagName!=="SCRIPT")e.inert=v})};
    if(!ok){gate.classList.add("on");rest(true);var first=gate.querySelector("button");if(first)first.focus()}
    gate.querySelector("[data-hcp=yes]").addEventListener("click",function(){try{localStorage.setItem("yz-hcp","1")}catch(e){}gate.classList.remove("on");rest(false);var m=document.getElementById("main");if(m){m.tabIndex=-1;m.focus({preventScroll:true})}});
    gate.querySelector("[data-hcp=no]").addEventListener("click",function(){gate.querySelector(".note").classList.add("on")});
  }
})();
