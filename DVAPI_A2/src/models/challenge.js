const mongoose = require('mongoose');
const connectToDatabase = require('./db');

connectToDatabase().catch((err) => {
  console.error('Database connection failed:', err.message);
});

const challengeSchema = new mongoose.Schema({
  challengeNo: { type: Number, required: true, unique: true},
  flag: { type: String, required: true}
})

const Challenge = mongoose.model('Challenge', challengeSchema);

module.exports = Challenge;
