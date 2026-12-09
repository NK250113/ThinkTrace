# Node.jsの実行環境を用意
FROM node:22-alpine

# 作業ディレクトリ
WORKDIR /app

# package.jsonとpackage-lock.jsonをコピー
COPY package*.json ./

# Node.jsのライブラリをインストール
RUN npm install

# ソースコードをコピー
COPY . .

# Next.jsの開発サーバーを起動
CMD ["npm", "run", "dev", "--", "--hostname", "0.0.0.0"]