FROM node:latest

WORKDIR /app

COPY src /app/

RUN npm install

EXPOSE 3000

RUN npm install pm2 -g

# La app necesita escribir en uploads/; se crea y se da propiedad al usuario no privilegiado
RUN mkdir -p /app/uploads && chown -R node:node /app && chmod -R u+w /app/uploads

# Ejecutar como usuario no root (corrige docker:S6471)
USER node

# Start the application with PM2
CMD ["pm2-runtime", "start", "npm", "--", "start"]
