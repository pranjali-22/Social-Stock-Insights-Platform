// pages/index.js
import { useEffect, useState } from 'react';

export default function Home() {
  const [trending, setTrending] = useState([]);

  useEffect(() => {
    fetch('/api/trending')
      .then(res => res.json())
      .then(data => setTrending(data))
      .catch(console.error);
  }, []);

  return (
    <div style={{ padding: '2rem' }}>
      <h1>Trending Stocks</h1>
      {trending.length === 0 ? (
        <p>Loading...</p>
      ) : (
        <ul>
          {trending.map((item, index) => (
            <li key={index}>
              {item.ticker} - Score: {item.score}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}