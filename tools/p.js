const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);
await p.pdf({path:process.argv[3],format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,
headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:7px;width:100%;text-align:center;color:#999;font-family:sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',margin:{top:'0',bottom:'8mm'}});
await b.close()})()
