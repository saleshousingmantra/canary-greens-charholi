# -*- coding: utf-8 -*-
# Styles and script shared by the two calculator pages.
CALC_CSS = '<style>.calc{display:grid;gap:14px;margin:18px 0;padding:18px;border:1px solid #e4dccb;border-radius:14px;background:#fff}.calc .cf{display:flex;flex-direction:column;gap:6px}.calc label{font-weight:600;font-size:15px}.calc input,.calc select{width:100%;padding:12px 14px;border:1px solid #b9b09b;border-radius:10px;font-size:16px;background:#fff;color:#1f1b14}.calc .out{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:6px 0 0}.calc .out>div{background:#f7f2e6;border-radius:12px;padding:14px}.calc .out dt{font-size:13px;color:#4f4a3d}.calc .out dd{margin:4px 0 0;font-weight:700;font-size:20px;color:#1f1b14;overflow-wrap:anywhere}</style>'
CALC_JS = """<script>
(function(){var $=function(i){return document.getElementById(i)};var f=function(n){return '\\u20b9'+Math.round(n).toLocaleString('en-IN')};
function emi(){var p=+$('c-price').value||0,d=+$('c-down').value||0,r=(+$('c-rate').value||0)/1200,n=(+$('c-years').value||0)*12;var loan=p*(1-d/100),e=r?loan*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1):loan/(n||1);
$('o-loan').textContent=f(loan);$('o-emi').textContent=f(e);$('o-int').textContent=f(e*n-loan);$('o-down').textContent=f(p*d/100);$('o-inc').textContent=f(e/0.4)}
function cost(){var t=0;['k-base','k-floor','k-stamp','k-reg','k-gst','k-other'].forEach(function(i){t+=+$(i).value||0});$('k-total').textContent=f(t);var a=+$('k-area').value||0,s=+$('k-sale').value||0;$('k-ps').textContent=a?f(t/a):'-';$('k-pss').textContent=s?f(t/s):'-'}
['c-price','c-down','c-rate','c-years'].forEach(function(i){if($(i))$(i).addEventListener('input',emi)});
['k-base','k-floor','k-stamp','k-reg','k-gst','k-other','k-area','k-sale'].forEach(function(i){if($(i))$(i).addEventListener('input',cost)});
if($('c-price'))emi();if($('k-base'))cost();
var s=$('c-pick');if(s)s.addEventListener('change',function(){if(this.value){$('c-price').value=this.value;emi()}});
var k=$('k-pick');if(k)k.addEventListener('change',function(){if(this.value){var v=this.value.split('|');$('k-base').value=v[0];$('k-area').value=v[1];$('k-sale').value=v[2];cost()}});})();
</script>"""
