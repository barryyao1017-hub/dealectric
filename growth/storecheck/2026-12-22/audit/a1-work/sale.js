(()=>document.body.innerText.replace(/\n+/g,' | ').match(/.{0,200}(Christmas|\$10|\$30|\$90|Dec|gift|packag|code|off).{0,200}/ig).slice(0,12).join('\n'))()
