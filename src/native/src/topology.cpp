#include "native_collectors.h"
#include <sstream>
#include <memory>
#ifdef _WIN32
#include <windows.h>
std::string collect_topology_json(){DWORD bytes=0;GetLogicalProcessorInformationEx(RelationAll,nullptr,&bytes);if(GetLastError()!=ERROR_INSUFFICIENT_BUFFER||!bytes)return "{\"available\":false}";auto b=std::make_unique<unsigned char[]>(bytes);auto p=reinterpret_cast<PSYSTEM_LOGICAL_PROCESSOR_INFORMATION_EX>(b.get());if(!GetLogicalProcessorInformationEx(RelationAll,p,&bytes))return "{\"available\":false}";unsigned cores=0,caches=0,numa=0,packages=0;DWORD off=0;while(off<bytes){auto x=reinterpret_cast<PSYSTEM_LOGICAL_PROCESSOR_INFORMATION_EX>(b.get()+off);switch(x->Relationship){case RelationProcessorCore:cores++;break;case RelationCache:caches++;break;case RelationNumaNode:numa++;break;case RelationProcessorPackage:packages++;break;default:break;}if(!x->Size)break;off+=x->Size;}std::ostringstream o;o<<"{\"available\":true,\"core_records\":"<<cores<<",\"cache_records\":"<<caches<<",\"numa_records\":"<<numa<<",\"package_records\":"<<packages<<"}";return o.str();}
#else
std::string collect_topology_json(){return "{\"available\":false}";}
#endif
