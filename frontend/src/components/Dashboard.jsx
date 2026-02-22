import { useEffect, useState } from "react";
import { generateMetric, getMetrics, getPrediction } from "../services/api";

export default function Dashboard() {
  const [metrics, setMetrics] = useState([]);
  const [prediction, setPrediction] = useState(null);

  const loadData = async () => {
    const res = await getMetrics();
    setMetrics(res.data);

    const pred = await getPrediction();
    setPrediction(pred.data.future_capacity_estimate);
  };

  const handleGenerate = async () => {
    await generateMetric();
    loadData();
  };

  useEffect(() => {
    loadData();
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Hybrid Cloud Storage Monitor</h1>

      <button onClick={handleGenerate}>
        Generate Storage Metric
      </button>

      <h3>Predicted Capacity (Future):</h3>
      <p>{prediction ? prediction.toFixed(2) + "%" : "Not enough data"}</p>

      <ul>
        {metrics.map((m, index) => (
          <li key={index}>
            Latency: {m.latency_ms.toFixed(2)} ms | Capacity: {m.capacity_used_percent.toFixed(2)}%
          </li>
        ))}
      </ul>
    </div>
  );
}
