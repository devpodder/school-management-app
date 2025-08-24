
const ForkTsCheckerWebpackPlugin = require('fork-ts-checker-webpack-plugin');

module.exports = process.env.NODE_ENV === 'production' ? [
  new ForkTsCheckerWebpackPlugin(),
] : [];
