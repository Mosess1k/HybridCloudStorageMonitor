import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000"
});

export const generateMetric = () => API.post("/metrics/generate");
export const getMetrics = () => API.get("/metrics");
export const getAnomalies = () => API.get("/metrics/anomalies");
export const getPrediction = () => API.get("/metrics/predict-capacity");
