import { useState } from 'react';
import DietForm from './components/DietForm';
import DietResult from './components/DietResult';

export default function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-emerald-50">
      <div className="max-w-2xl mx-auto px-4 py-10">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-800">
            🥦 AI Diet Advisor
          </h1>
          <p className="text-gray-500 mt-2 text-sm">
            Powered by Groq LLaMA-3 · Personalized nutrition, not generic advice
          </p>
        </div>

        {/* Content */}
        {!result ? (
          <DietForm onResult={setResult} />
        ) : (
          <DietResult result={result} onReset={() => setResult(null)} />
        )}
      </div>
    </div>
  );
}