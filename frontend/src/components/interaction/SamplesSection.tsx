import MedicationIcon from "@mui/icons-material/Medication";
import {
    Box,
    Button,
    Paper,
    Stack,
    Typography,
} from "@mui/material";

const SamplesSection = () => {
    return (
        <Stack spacing={1}>
            <Typography
                variant="subtitle1"
                sx={{ fontWeight: 600 }}
            >
                Samples Distributed
            </Typography>

            <Paper
                variant="outlined"
                sx={{
                    p: 2,
                    borderRadius: 2,
                }}
            >
                <Box
                    sx={{
                        display: "flex",
                        justifyContent: "space-between",
                        alignItems: "center",
                    }}
                >
                    <Typography color="text.secondary">
                        No samples added.
                    </Typography>

                    <Button
                        variant="outlined"
                        size="small"
                        startIcon={<MedicationIcon />}
                    >
                        Add Sample
                    </Button>
                </Box>
            </Paper>
        </Stack>
    );
};

export default SamplesSection;