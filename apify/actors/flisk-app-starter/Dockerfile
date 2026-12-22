FROM apify/actor-node:20
USER root
RUN apk add --no-cache git zip && chown -R myuser:myuser /usr/src/app
USER myuser
COPY --chown=myuser package.json ./
RUN npm install --ignore-scripts --omit=dev --omit=optional --no-audit --no-fund
COPY --chown=myuser README.md package.json ./
COPY --chown=myuser .actor ./.actor
COPY --chown=myuser src ./src
CMD ["npm", "start", "--silent"]
