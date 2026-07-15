import {
  AppBar,
  Toolbar,
  Typography,
} from "@mui/material";

const Navbar = () => {
  return (
    <AppBar
      position="fixed"
      color="inherit"
      elevation={1}
    >
      <Toolbar>

        <Typography
          variant="h6"
          sx={{ flexGrow: 1 }}
        >
          CRM AI HCP
        </Typography>

      </Toolbar>
    </AppBar>
  );
};

export default Navbar;