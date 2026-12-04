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
