npx esbuild src/app.js --bundle --minify --format=iife --loader:.json=json --outfile=dist/app.js --log-level=warning && python3 -c "
h=open('base.html').read();j=open('dist/app.js').read().replace('</script','<\\\\/script');open('dist/index.html','w').write(h.replace('/*APP*/',j));print(len(h)+len(j))"
