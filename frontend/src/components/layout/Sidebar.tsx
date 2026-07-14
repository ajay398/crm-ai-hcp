// import {
//   Drawer,
//   List,
//   ListItemButton,
//   ListItemText,
//   Toolbar,
// } from "@mui/material";

// const drawerWidth = 240;

// const Sidebar = () => {
//   return (
//     <Drawer
//       variant="permanent"
//       sx={{
//         width: drawerWidth,
//         "& .MuiDrawer-paper": {
//           width: drawerWidth,
//           boxSizing: "border-box",
//         },
//       }}
//     >
//       <Toolbar />

//       <List>

//         <ListItemButton>
//           <ListItemText primary="Dashboard" />
//         </ListItemButton>

//         <ListItemButton>
//           <ListItemText primary="HCPs" />
//         </ListItemButton>

//         <ListItemButton>
//           <ListItemText primary="Products" />
//         </ListItemButton>

//         <ListItemButton>
//           <ListItemText primary="Interactions" />
//         </ListItemButton>

//         <ListItemButton>
//           <ListItemText primary="AI Assistant" />
//         </ListItemButton>

//       </List>

//     </Drawer>
//   );
// };

// export default Sidebar;



import {
  Drawer,
  List,
  ListItemButton,
  ListItemText,
  Toolbar,
} from "@mui/material";

const drawerWidth = 240;

export const Sidebar = () => {
  return (
    <Drawer
      variant="permanent"
      sx={{
        width: drawerWidth,
        "& .MuiDrawer-paper": {
          width: drawerWidth,
          boxSizing: "border-box",
        },
      }}
    >
      <Toolbar />
      <List>
        <ListItemButton>
          <ListItemText primary="Dashboard" />
        </ListItemButton>
      </List>
    </Drawer>
  );
};