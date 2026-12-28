/* Serial barcode label, 50 x 22 mm: QR (opens the check page on a phone) + Code 128 (handheld scanners).
   Needs assets/vendor/qrcode-generator and jsbarcode. Geometry in mm; brand/print uses the same layout. */
window.YzLabel=(function(){
  var W=50,H=22,X=0.254; /* X = Code 128 bar module, 10 mil: 3 dots at 300 dpi, 2 at 203 dpi */
  function e(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  function fmt(c){return c.replace(/(.{4})(?=.)/g,"$1-")}
  function qr(text,x0,y0,size){
    var q=qrcode(0,"M");q.addData(text);q.make();
    var n=q.getModuleCount(),c=size/n,p="";
    for(var r=0;r<n;r++)for(var k=0;k<n;k++){
      if(!q.isDark(r,k))continue;var k2=k;while(k2+1<n&&q.isDark(r,k2+1))k2++;
      p+="M"+(x0+k*c).toFixed(3)+" "+(y0+r*c).toFixed(3)+"h"+((k2-k+1)*c).toFixed(3)+"v"+c.toFixed(3)+"H"+(x0+k*c).toFixed(3)+"z";k=k2}
    return p}
  function code128(text,y0,h){
    var d={};JsBarcode(d,text,{format:"CODE128B"}); /* set B only: automatic mode mis-encodes codes that start with 99 */
    var bits=d.encodings.map(function(v){return v.data}).join(""),x=(W-bits.length*X)/2,p="";
    for(var i=0;i<bits.length;i++){if(bits[i]!=="1")continue;var j=i;while(bits[j+1]==="1")j++;
      p+="M"+(x+i*X).toFixed(3)+" "+y0+"h"+((j-i+1)*X).toFixed(3)+"v"+h+"H"+(x+i*X).toFixed(3)+"z";i=j}
    return p}
  /* o: {code, url, roll, seq, lot, exp}; lot and exp stay as blank lines until the batch is known */
  function svg(o){
    var id=o.roll?"R"+String(o.roll).padStart(4,"0")+" · "+String(o.seq).padStart(5,"0"):"";
    function f(l,v,x,w){return '<text x="'+x+'" y="11.6" font-size="2.3">'+l+'</text>'+(v?'<text x="'+(x+5.6)+'" y="11.6" font-size="2.5" font-weight="700">'+e(v)+'</text>':'<path d="M'+(x+5.6)+' 11.9h'+w+'v.12h-'+w+'z"/>')}
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'mm" height="'+H+'mm" font-family="Arial,Helvetica,sans-serif" fill="#000">'
      +'<path shape-rendering="crispEdges" d="'+qr(o.url,2,1.4,11.6)+'"/>'
      +'<text x="16.6" y="4.4" font-size="3.4" font-weight="700" font-family="ui-monospace,Menlo,Consolas,monospace">'+e(fmt(o.code))+'</text>'
      +'<text x="16.6" y="7.6" font-size="2.1">yezret.eu/verify</text>'
      +'<text x="48" y="7.6" font-size="2.1" text-anchor="end">'+e(id)+'</text>'
      +f("LOT",o.lot,16.6,10)+f("EXP",o.exp,34,8.2)
      +'<path shape-rendering="crispEdges" d="'+code128(o.code,14.8,5.6)+'"/></svg>'}
  /* format "roll": one label per page for a label printer; "a4": 3 x 11 on A4 */
  function print(list,format,title){
    var w=window.open("","_blank");if(!w)return false;
    var css=format==="a4"
      ?"@page{size:A4;margin:12mm 15mm}body{margin:0}.g{display:grid;grid-template-columns:repeat(3,50mm);gap:2.5mm 12mm}.l{height:22mm;break-inside:avoid;outline:.1mm dashed #bbb}"
      :"@page{size:50mm 22mm;margin:0}body{margin:0}.l{width:50mm;height:22mm;overflow:hidden;break-after:page}.l:last-child{break-after:auto}";
    w.document.write('<!doctype html><title>'+e(title)+'</title><style>'+css+'svg{display:block}</style><div class="g">'+list.map(function(o){return'<div class="l">'+svg(o)+'</div>'}).join("")+'</div>');
    w.document.close();w.focus();setTimeout(function(){w.print()},400);return true}
  return{svg:svg,print:print,fmt:fmt,W:W,H:H};
})();
