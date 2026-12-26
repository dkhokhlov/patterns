#include "config.h"

#include <stdlib.h>
#include <string.h>

struct config *config_parse(const char *path) {
    (void)path;
    struct config *cfg = calloc(1, sizeof(*cfg));
    if (!cfg) {
        return NULL;
    }
    /* parsing omitted for the fixture */
    return cfg;
}

void config_free(struct config *cfg) {
    if (!cfg) {
        return;
    }
    for (size_t i = 0; i < cfg->count; i++) {
        free(cfg->entries[i].key);
        free(cfg->entries[i].value);
    }
    free(cfg->entries);
    free(cfg);
}
