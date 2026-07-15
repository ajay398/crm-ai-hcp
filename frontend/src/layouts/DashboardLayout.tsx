import { Box, Toolbar } from "@mui/material";
import { Outlet } from "react-router-dom";

import Navbar from "../components/layout/Navbar";

const DashboardLayout = () => {
  return (
    <>
      <Navbar />

      <Box
        component="main"
        sx={{
          p: 4,
        }}
      >
        <Toolbar />

        <Outlet />
      </Box>
    </>
  );
};

export default DashboardLayout;