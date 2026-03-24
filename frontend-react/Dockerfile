FROM node:20-alpine

WORKDIR /app

# We don't copy package.json here and run npm install 
# because we want to mount the volume and let the developer 
# run install, or we can run it at startup.
# For this docker-compose dev setup, we'll make a startup script or run it directly.

CMD ["sh", "-c", "npm install && npm run dev -- --host"]
