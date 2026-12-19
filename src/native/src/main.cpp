#include "native_collectors.h"
#include <iostream>
#ifdef _WIN32
#include <windows.h>
int main(){SYSTEM_INFO si{};GetNativeSystemInfo(&si);MEMORYSTATUSEX m{};m.dwLength=sizeof(m);GlobalMemoryStatusEx(&m);std::cout<<"{\"logical_processors\":"<<si.dwNumberOfProcessors<<",\"page_size_bytes\":"<<si.dwPageSize<<",\"physical_memory_total_bytes\":"<<m.ullTotalPhys<<",\"physical_memory_available_bytes\":"<<m.ullAvailPhys<<",\"cpu\":"<<collect_cpu_json()<<",\"topology\":"<<collect_topology_json()<<"}";return 0;}
#else
int main(){std::cerr<<"Windows only\n";return 1;}
#endif
