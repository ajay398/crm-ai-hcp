import { Box, Toolbar } from "@mui/material";
import { Outlet } from "react-router-dom";

import Navbar from "../components/layout/Navbar";
// import Sidebar from "../components/layout/Sidebar";
import { Sidebar } from "../components/layout/Sidebar";

const DashboardLayout = () => {
  return (
    <Box sx={{ display: "flex" }}>

      <Navbar />

      <Sidebar />

      <Box
        component="main"
        sx={{
          flexGrow: 1,
          p: 3,
        }}
      >
        <Toolbar />

        <Outlet />

      </Box>

    </Box>
  );
};

export default DashboardLayout;