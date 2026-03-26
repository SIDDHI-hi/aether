FROM node:18-alpine

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm install

COPY . .

EXPOSE 5173

# We use --host to expose the Vite server outside the Docker container
CMD ["npm", "run", "dev", "--", "--host"]