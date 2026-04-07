import ReactMarkdown from 'react-markdown';

export default function DietResult({ result, onReset }) {
  if (!result) return null;

  // Replaces the dynamic tailwind color with a simple class name suffix
  const categoryClass = result.bmiCategory.replace(' ', '-');

  return (
    <div className="result-container">
      <div className="stats-grid">
        <div className="stat-card">
          <p className="stat-label">BMI</p>
          <p className="stat-value">{result.bmi}</p>
          <span className={`bmi-badge bmi-${categoryClass}`}>
            {result.bmiCategory}
          </span>
        </div>
        <div className="stat-card">
          <p className="stat-label">Daily Calories</p>
          <p className="stat-value">{result.dailyCalories}</p>
          <p className="stat-label">kcal / day</p>
        </div>
        <div className="stat-card">
          <p className="stat-label">Plan For</p>
          <p className="stat-value" style={{fontSize: '1rem'}}>{result.userName}</p>
        </div>
      </div>

      <div className="recommendation-box">
        <h3 style={{marginTop: 0}}>🥗 Personalized Diet Plan</h3>
        <ReactMarkdown>{result.recommendation}</ReactMarkdown>
      </div>

      <button onClick={onReset} className="submit-btn" style={{backgroundColor: '#6b7280'}}>
        Generate another plan
      </button>
    </div>
  );
}