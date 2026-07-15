import SearchIcon from "@mui/icons-material/Search";
import {
    Box,
    Button,
    Paper,
    Stack,
    Typography,
} from "@mui/material";

const MaterialsSection = () => {
    return (
        <Stack spacing={1}>
            <Typography
                variant="subtitle1"
                sx={{ fontWeight: 600 }}
            >
                Materials Shared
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
                        No materials added.
                    </Typography>

                    <Button
                        variant="outlined"
                        size="small"
                        startIcon={<SearchIcon />}
                    >
                        Search / Add
                    </Button>
                </Box>
            </Paper>
        </Stack>
    );
};

export default MaterialsSection;