import MicIcon from "@mui/icons-material/Mic";
import { Button, Stack } from "@mui/material";

const VoiceNoteSection = () => {
  return (
    <Stack spacing={1}>
      <Button
        variant="outlined"
        startIcon={<MicIcon />}
        sx={{
          justifyContent: "flex-start",
          textTransform: "none",
          borderRadius: 2,
        }}
      >
        Summarize from Voice Note (Requires Consent)
      </Button>
    </Stack>
  );
};

export default VoiceNoteSection;