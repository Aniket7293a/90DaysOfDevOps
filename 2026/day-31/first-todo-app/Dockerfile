 #Base image
 FROM node:22-slim

 #Set Working directory
 WORKDIR /app

 #Copy req. code
 COPY package*.json ./

 #Install dependencies
 RUN npm install

 #Copy entire code
 COPY . .

 #Expose docu.
 EXPOSE 4000

 #Run application
 CMD ["npm","start"]
