import React from 'react';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>⚽ Pitch Doctor</h1>
        <p>AI-Powered Youth Soccer Coaching Assistant</p>
      </header>

      <main className="App-main">
        <section className="hero">
          <h2>Welcome, Coach!</h2>
          <p>
            Pitch Doctor helps you create better practice plans, choose the right formations,
            and provide personalized coaching advice for your players.
          </p>
        </section>

        <section className="features">
          <div className="feature-card">
            <h3>📋 Practice Plans</h3>
            <p>Generate age-appropriate practice plans tailored to your team's needs</p>
          </div>

          <div className="feature-card">
            <h3>⚡ Formations</h3>
            <p>Get intelligent formation recommendations based on player strengths</p>
          </div>

          <div className="feature-card">
            <h3>👤 Player Coaching</h3>
            <p>Receive personalized coaching advice for individual player development</p>
          </div>
        </section>

        <section className="cta">
          <p>This is a placeholder frontend. The full application is coming soon!</p>
          <p>Backend API is ready and can be accessed via the API Gateway endpoint.</p>
        </section>
      </main>

      <footer className="App-footer">
        <p>Built with Amazon Bedrock AgentCore</p>
      </footer>
    </div>
  );
}

export default App;
