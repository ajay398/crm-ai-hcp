import {
  AppBar,
  Toolbar,
  Typography,
} from "@mui/material";

const Navbar = () => {
  return (
    <AppBar position="fixed">

      <Toolbar>

        <Typography
          variant="h6"
          sx={{ flexGrow: 1 }}
        >
          CRM AI HCP
        </Typography>

        <Typography>
          Welcome, Ajay
        </Typography>

      </Toolbar>

    </AppBar>
  );
};

export default Navbar;