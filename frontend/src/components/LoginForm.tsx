import { FormEvent, useState } from "react";

type LoginFormProps = {
  onLogin: (username: string, password: string) => Promise<void>;
  loading: boolean;
};

export function LoginForm({ onLogin, loading }: LoginFormProps) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const submit = async (event: FormEvent) => {
    event.preventDefault();
    await onLogin(username, password);
  };

  return (
    <form className="card login-form" onSubmit={submit}>
      <h3>API Login</h3>
      <label>
        Username
        <input value={username} onChange={(event) => setUsername(event.target.value)} required />
      </label>
      <label>
        Password
        <input
          type="password"
          value={password}
          onChange={(event) => setPassword(event.target.value)}
          required
        />
      </label>
      <button type="submit" disabled={loading}>
        {loading ? "Signing in..." : "Sign in"}
      </button>
    </form>
  );
}
