import {
  Paper,
  Typography,
} from "@mui/material";

const AISuggestionSection = () => {
  return (
    <Paper
      variant="outlined"
      sx={{
        p: 2,
        bgcolor: "#fafafa",
        borderRadius: 2,
      }}
    >
      <Typography
        variant="subtitle1"
        sx={{
          fontWeight: 600,
          mb: 1,
        }}
      >
        AI Suggested Follow-ups
      </Typography>

      <Typography variant="body2">
        • Schedule follow-up meeting in 2 weeks
      </Typography>

      <Typography variant="body2">
        • Send CardioX Product Brochure
      </Typography>

      <Typography variant="body2">
        • Invite Dr. Sharma to advisory session
      </Typography>
    </Paper>
  );
};

export default AISuggestionSection;