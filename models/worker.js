const mongoose = require("mongoose");

const workerSchema = new mongoose.Schema({
    name: String,
    phone: String,
    service: String,
    address: String,
    cost: Number,
    lat: Number,
    lon: Number,
    slots: [String]
});

module.exports = mongoose.model("Worker", workerSchema);