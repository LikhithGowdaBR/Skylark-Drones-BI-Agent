import React from 'react';

function ChatBox({ question, answer, onQuestionChange, onAsk }) {
  return (
    <div style={{ maxWidth: '700px', margin: '0 auto' }}>
      <input
        value={question}
        onChange={(e) => onQuestionChange(e.target.value)}
        placeholder="Ask a business question"
        style={{ width: '100%', padding: '10px', marginBottom: '10px' }}
      />
      <button onClick={onAsk} style={{ padding: '10px 16px' }}>
        Ask
      </button>
      <div style={{ marginTop: '20px', padding: '12px', background: '#f5f5f5' }}>
        {answer || 'Your answer will appear here.'}
      </div>
    </div>
  );
}

export default ChatBox;
