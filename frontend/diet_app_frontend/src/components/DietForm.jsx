import { useState } from 'react';
import { recommendDiet } from '../api/ApiDiet.js';

const initialState = {
  name: '', email: '', age: '', gender: 'male',
  heightCm: '', weightKg: '', activityLevel: 'moderate',
  goal: 'weight_loss', dietPreference: 'vegetarian',
  healthConditions: 'None'
};

export default function DietForm({ onResult }) {
  const [form, setForm] = useState(initialState);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handle = (e) =>
    setForm(prev => ({ ...prev, [e.target.name]: e.target.value }));

  const submit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      const payload = {
        ...form,
        age: parseInt(form.age),
        heightCm: parseFloat(form.heightCm),
        weightKg: parseFloat(form.weightKg),
      };
      const result = await recommendDiet(payload);
      onResult(result);
    } catch (err) {
      setError(err.response?.data?.message || 'Something went wrong. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={submit} className="diet-form">
      <h2 className="form-title">Your Health Profile</h2>

      {/* Name and Email */}
      <div className="grid-row grid-2">
        <div className="field-group">
          <label className="label">Full Name</label>
          <input name="name" value={form.name} onChange={handle}
            className="input-field" placeholder="John Doe" required />
        </div>
        <div className="field-group">
          <label className="label">Email</label>
          <input name="email" type="email" value={form.email} onChange={handle}
            className="input-field" placeholder="you@email.com" required />
        </div>
      </div>

      {/* Age, Height, Weight */}
      <div className="grid-row grid-3">
        <div className="field-group">
          <label className="label">Age</label>
          <input name="age" type="number" value={form.age} onChange={handle}
            className="input-field" placeholder="25" min="10" max="100" required />
        </div>
        <div className="field-group">
          <label className="label">Height (cm)</label>
          <input name="heightCm" type="number" value={form.heightCm} onChange={handle}
            className="input-field" placeholder="170" required />
        </div>
        <div className="field-group">
          <label className="label">Weight (kg)</label>
          <input name="weightKg" type="number" value={form.weightKg} onChange={handle}
            className="input-field" placeholder="70" required />
        </div>
      </div>

      {/* Gender and Activity Level */}
      <div className="grid-row grid-2">
        <div className="field-group">
          <label className="label">Gender</label>
          <select name="gender" value={form.gender} onChange={handle} className="input-field">
            <option value="male">Male</option>
            <option value="female">Female</option>
          </select>
        </div>
        <div className="field-group">
          <label className="label">Activity Level</label>
          <select name="activityLevel" value={form.activityLevel} onChange={handle} className="input-field">
            <option value="sedentary">Sedentary (desk job)</option>
            <option value="light">Light (1-3x/week)</option>
            <option value="moderate">Moderate (3-5x/week)</option>
            <option value="active">Active (6-7x/week)</option>
            <option value="very_active">Very Active (2x/day)</option>
          </select>
        </div>
      </div>

      {/* Goal and Diet Preference */}
      <div className="grid-row grid-2">
        <div className="field-group">
          <label className="label">Health Goal</label>
          <select name="goal" value={form.goal} onChange={handle} className="input-field">
            <option value="weight_loss">Weight Loss</option>
            <option value="maintain">Maintain Weight</option>
            <option value="weight_gain">Weight Gain</option>
          </select>
        </div>
        <div className="field-group">
          <label className="label">Diet Preference</label>
          <select name="dietPreference" value={form.dietPreference} onChange={handle} className="input-field">
            <option value="vegetarian">Vegetarian</option>
            <option value="non_vegetarian">Non-Vegetarian</option>
            <option value="vegan">Vegan</option>
          </select>
        </div>
      </div>

      {/* Health Conditions */}
      <div className="field-group" style={{marginBottom: '1rem'}}>
        <label className="label">Health Conditions (optional)</label>
        <input name="healthConditions" value={form.healthConditions} onChange={handle}
          className="input-field" placeholder="e.g. Diabetes, Hypertension" />
      </div>

      {error && <p style={{color: '#ef4444', fontSize: '14px', margin: '10px 0'}}>{error}</p>}

      <button type="submit" disabled={loading} className="submit-btn">
        {loading ? '🤖 AI is analyzing your profile...' : 'Generate My Diet Plan'}
      </button>
    </form>
  );
}