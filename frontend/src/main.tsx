import React from "react";
import ReactDOM from "react-dom/client";

import { ThemeProvider } from "@mui/material/styles";
import { CssBaseline } from "@mui/material";

import { QueryClient } from "@tanstack/react-query";
import { QueryClientProvider } from "@tanstack/react-query";

import App from "./App";
import theme from "./theme/theme";

import { ToastContainer } from "react-toastify";
import "react-toastify/dist/ReactToastify.css";

const queryClient = new QueryClient();

ReactDOM.createRoot(
  document.getElementById("root")!
).render(
  <React.StrictMode>

    <QueryClientProvider
      client={queryClient}
    >

      <ThemeProvider theme={theme}>

        <CssBaseline />

        <App />

      </ThemeProvider>

    </QueryClientProvider>
    
    <ToastContainer
      position="top-right"
      autoClose={3000}
    />

  </React.StrictMode>
);