#ifndef CONFIG_H
#define CONFIG_H

#include <stddef.h>

struct config_entry {
    char *key;
    char *value;
};

struct config {
    struct config_entry *entries;
    size_t count;
};

struct config *config_parse(const char *path);
void config_free(struct config *cfg);

#endif
