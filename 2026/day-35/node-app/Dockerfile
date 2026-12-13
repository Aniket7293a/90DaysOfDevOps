FROM node:22

WORKDIR \app

COPY package.json .

RUN npm install

USER node

COPY . .

EXPOSE 3000

CMD ["npm", "start"]
