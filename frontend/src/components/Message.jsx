import React from 'react';

function Message({ text, role = 'assistant' }) {
  return (
    <div style={{ marginBottom: '10px', textAlign: role === 'user' ? 'right' : 'left' }}>
      <strong>{role === 'user' ? 'You' : 'AI'}:</strong> {text}
    </div>
  );
}

export default Message;
