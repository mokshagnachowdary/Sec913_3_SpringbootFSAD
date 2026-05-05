import { useEffect, useRef, useState } from "react";
import "./App.css";

const BASE_URL = "http://127.0.0.1:8001";

const App = () => {
  const [isSignin, setIsSignIn] = useState(true);
  const finput = useRef();

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  useEffect(() => {
    finput.current?.focus();
  }, [isSignin]);

  function switchWindow() {
    setIsSignIn((prev) => !prev);
    setUsername("");
    setPassword("");
  }

  // 🔐 LOGIN
 async function signin() {
  if (!username || !password) {
    alert("Enter username & password");
    return;
  }

  try {
    const res = await fetch(`${BASE_URL}/login`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ username, password }),
    });

    const data = await res.json();   // 👈 ALWAYS READ RESPONSE

    console.log("RESPONSE:", data);

    if (res.status === 200 && data.UserStatus === 1) {
      alert("Login Successful ✅");
    } else {
      alert(data.detail || "Invalid credentials ❌");
    }

  } catch (err) {
    console.error(err);
    alert("Server Error ❌");
  }
}

  // 📝 REGISTER
  async function signup() {
    if (!username || !password) {
      alert("Fill all fields");
      return;
    }

    try {
      const res = await fetch(`${BASE_URL}/add_user`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          username,
          password,
          role: 2,
          pending_task: 0,
        }),
      });

      const data = await res.json();
      console.log(data);

      if (!res.ok) {
        throw new Error(data.detail || "Signup failed");
      }

      alert("User Registered ✅");
      setIsSignIn(true);
    } catch (err) {
      console.error(err);
      alert("Signup Failed ❌");
    }
  }

  return (
    <div className="app">
      <div className="container">
        <h2>{isSignin ? "Login" : "Create Account"}</h2>

        {isSignin ? (
          <>
            <input
              ref={finput}
              type="text"
              placeholder="Username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
            />

            <input
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />

            <button onClick={signin}>Login</button>

            <p onClick={switchWindow}>
              Don't have an account? <b>Sign up</b>
            </p>
          </>
        ) : (
          <>
            <input
              ref={finput}
              type="text"
              placeholder="Username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
            />

            <input
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />

            <button onClick={signup}>Register</button>

            <p onClick={switchWindow}>
              Already have an account? <b>Login</b>
            </p>
          </>
        )}
      </div>
    </div>
  );
};

export default App;