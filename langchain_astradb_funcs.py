"""مولّد تلقائياً — مكتبة langchain_astradb لـ APL.

مكتبة langchain_astradb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_astradb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_ASTRADB_FUNCS = {
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_استرا_DB_تشات_ميساج_هيستوري": "langchain_astradb.chat_message_histories.AstraDBChatMessageHistory",
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_استرا_DB_تشات_ميساج_هيستوري_أضف_ميساجيس": "langchain_astradb.chat_message_histories.AstraDBChatMessageHistory.add_messages",
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_استرا_DB_تشات_ميساج_هيستوري_اجيت_ميساجيس": "langchain_astradb.chat_message_histories.AstraDBChatMessageHistory.aget_messages",
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_استرا_DB_تشات_ميساج_هيستوري_اد_ميساجيس": "langchain_astradb.chat_message_histories.AstraDBChatMessageHistory.aadd_messages",
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_استرا_DB_تشات_ميساج_هيستوري_اكلير": "langchain_astradb.chat_message_histories.AstraDBChatMessageHistory.aclear",
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_استرا_DB_تشات_ميساج_هيستوري_امسح": "langchain_astradb.chat_message_histories.AstraDBChatMessageHistory.clear",
    "لانجتشين_استرادب_دوكومينت_لوديرس_استرا_DB_لودير": "langchain_astradb.document_loaders.AstraDBLoader",
    "لانجتشين_استرادب_دوكومينت_لوديرس_استرا_DB_لودير_الازي_حمّل": "langchain_astradb.document_loaders.AstraDBLoader.alazy_load",
    "لانجتشين_استرادب_دوكومينت_لوديرس_استرا_DB_لودير_الود": "langchain_astradb.document_loaders.AstraDBLoader.aload",
    "لانجتشين_استرادب_دوكومينت_لوديرس_استرا_DB_لودير_كسول_حمّل": "langchain_astradb.document_loaders.AstraDBLoader.lazy_load",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة": "langchain_astradb.cache.AstraDBCache",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_احذف": "langchain_astradb.cache.AstraDBCache.delete",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_احذف_ثراوغ_لم": "langchain_astradb.cache.AstraDBCache.delete_through_llm",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_اديليت": "langchain_astradb.cache.AstraDBCache.adelete",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_اديليت_ثراوغ_لم": "langchain_astradb.cache.AstraDBCache.adelete_through_llm",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_اكلير": "langchain_astradb.cache.AstraDBCache.aclear",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_الوكوب": "langchain_astradb.cache.AstraDBCache.alookup",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_امسح": "langchain_astradb.cache.AstraDBCache.clear",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_اوبدات": "langchain_astradb.cache.AstraDBCache.aupdate",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_حدّث": "langchain_astradb.cache.AstraDBCache.update",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_ذاكرة_مؤقتة_لوكوب": "langchain_astradb.cache.AstraDBCache.lookup",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة": "langchain_astradb.cache.AstraDBSemanticCache",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_احذف_حسب_دوكومينت_يد": "langchain_astradb.cache.AstraDBSemanticCache.delete_by_document_id",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_اديليت_حسب_دوكومينت_يد": "langchain_astradb.cache.AstraDBSemanticCache.adelete_by_document_id",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_اكلير": "langchain_astradb.cache.AstraDBSemanticCache.aclear",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_الوكوب": "langchain_astradb.cache.AstraDBSemanticCache.alookup",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_الوكوب_ويث_يد": "langchain_astradb.cache.AstraDBSemanticCache.alookup_with_id",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_الوكوب_ويث_يد_ثراوغ_لم": "langchain_astradb.cache.AstraDBSemanticCache.alookup_with_id_through_llm",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_امسح": "langchain_astradb.cache.AstraDBSemanticCache.clear",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_اوبدات": "langchain_astradb.cache.AstraDBSemanticCache.aupdate",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_حدّث": "langchain_astradb.cache.AstraDBSemanticCache.update",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_لوكوب": "langchain_astradb.cache.AstraDBSemanticCache.lookup",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_لوكوب_ويث_يد": "langchain_astradb.cache.AstraDBSemanticCache.lookup_with_id",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_استرا_DB_سيمانتيك_ذاكرة_مؤقتة_لوكوب_ويث_يد_ثراوغ_لم": "langchain_astradb.cache.AstraDBSemanticCache.lookup_with_id_through_llm",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور": "langchain_astradb.storage.AstraDBBaseStore",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_امجيت": "langchain_astradb.storage.AstraDBBaseStore.amget",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_امديليت": "langchain_astradb.storage.AstraDBBaseStore.amdelete",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_امسيت": "langchain_astradb.storage.AstraDBBaseStore.amset",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_ديكود_قيمة": "langchain_astradb.storage.AstraDBBaseStore.decode_value",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_مجيت": "langchain_astradb.storage.AstraDBBaseStore.mget",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_مديليت": "langchain_astradb.storage.AstraDBBaseStore.mdelete",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_مسيت": "langchain_astradb.storage.AstraDBBaseStore.mset",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_يلد_مفاتيح": "langchain_astradb.storage.AstraDBBaseStore.ayield_keys",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_يلد_مفاتيح_2": "langchain_astradb.storage.AstraDBBaseStore.yield_keys",
    "لانجتشين_استرادب_ستوراج_استرا_DB_أساس_ستور_ينكود_قيمة": "langchain_astradb.storage.AstraDBBaseStore.encode_value",
    "لانجتشين_استرادب_ستوراج_استرا_DB_بيت_ستور": "langchain_astradb.storage.AstraDBByteStore",
    "لانجتشين_استرادب_ستوراج_استرا_DB_بيت_ستور_ديكود_قيمة": "langchain_astradb.storage.AstraDBByteStore.decode_value",
    "لانجتشين_استرادب_ستوراج_استرا_DB_بيت_ستور_ينكود_قيمة": "langchain_astradb.storage.AstraDBByteStore.encode_value",
    "لانجتشين_استرادب_ستوراج_استرا_DB_ستور": "langchain_astradb.storage.AstraDBStore",
    "لانجتشين_استرادب_ستوراج_استرا_DB_ستور_ديكود_قيمة": "langchain_astradb.storage.AstraDBStore.decode_value",
    "لانجتشين_استرادب_ستوراج_استرا_DB_ستور_ينكود_قيمة": "langchain_astradb.storage.AstraDBStore.encode_value",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور": "langchain_astradb.vectorstores.AstraDBVectorStore",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_أضف_تيكستس": "langchain_astradb.vectorstores.AstraDBVectorStore.add_texts",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_astradb.vectorstores.AstraDBVectorStore.max_marginal_relevance_search",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.max_marginal_relevance_search_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اجيت_حسب_دوكومينت_يد": "langchain_astradb.vectorstores.AstraDBVectorStore.aget_by_document_id",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اجيت_حسب_دوكومينت_يدس": "langchain_astradb.vectorstores.AstraDBVectorStore.aget_by_document_ids",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اجيت_حسب_يدس": "langchain_astradb.vectorstores.AstraDBVectorStore.aget_by_ids",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_احذف": "langchain_astradb.vectorstores.AstraDBVectorStore.delete",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_احذف_حسب_دوكومينت_يد": "langchain_astradb.vectorstores.AstraDBVectorStore.delete_by_document_id",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_احذف_حسب_ميتاداتا_صفّي": "langchain_astradb.vectorstores.AstraDBVectorStore.delete_by_metadata_filter",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_احذف_كوليكتيون": "langchain_astradb.vectorstores.AstraDBVectorStore.delete_collection",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اد_تيكستس": "langchain_astradb.vectorstores.AstraDBVectorStore.aadd_texts",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اديليت": "langchain_astradb.vectorstores.AstraDBVectorStore.adelete",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اديليت_حسب_دوكومينت_يد": "langchain_astradb.vectorstores.AstraDBVectorStore.adelete_by_document_id",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اديليت_حسب_ميتاداتا_صفّي": "langchain_astradb.vectorstores.AstraDBVectorStore.adelete_by_metadata_filter",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اديليت_كوليكتيون": "langchain_astradb.vectorstores.AstraDBVectorStore.adelete_collection",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_ارون_كويري": "langchain_astradb.vectorstores.AstraDBVectorStore.arun_query",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_ارون_كويري_راو": "langchain_astradb.vectorstores.AstraDBVectorStore.arun_query_raw",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_سكور": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search_with_score",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search_with_score_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_سكور_يد": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search_with_score_id",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_سكور_يد_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search_with_score_id_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_يمبيدينج": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search_with_embedding",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اسيميلاريتي_سيرتش_ويث_يمبيدينج_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.asimilarity_search_with_embedding_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_افروم_تيكستس": "langchain_astradb.vectorstores.AstraDBVectorStore.afrom_texts",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_افروم_دوكومينتس": "langchain_astradb.vectorstores.AstraDBVectorStore.afrom_documents",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اكلير": "langchain_astradb.vectorstores.AstraDBVectorStore.aclear",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اماكس_مارجينال_ريليفانك_سيرتش": "langchain_astradb.vectorstores.AstraDBVectorStore.amax_marginal_relevance_search",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اماكس_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.amax_marginal_relevance_search_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_امسح": "langchain_astradb.vectorstores.AstraDBVectorStore.clear",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اميتاداتا_سيرتش": "langchain_astradb.vectorstores.AstraDBVectorStore.ametadata_search",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_انسخ": "langchain_astradb.vectorstores.AstraDBVectorStore.copy",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_اوبدات_ميتاداتا": "langchain_astradb.vectorstores.AstraDBVectorStore.aupdate_metadata",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_جلب_حسب_دوكومينت_يد": "langchain_astradb.vectorstores.AstraDBVectorStore.get_by_document_id",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_جلب_حسب_دوكومينت_يدس": "langchain_astradb.vectorstores.AstraDBVectorStore.get_by_document_ids",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_جلب_حسب_يدس": "langchain_astradb.vectorstores.AstraDBVectorStore.get_by_ids",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_حدّث_ميتاداتا": "langchain_astradb.vectorstores.AstraDBVectorStore.update_metadata",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_خطأ": "langchain_astradb.vectorstores.AstraDBVectorStoreError",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search_with_score",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search_with_score_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور_يد": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search_with_score_id",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور_يد_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search_with_score_id_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_يمبيدينج": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search_with_embedding",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_يمبيدينج_حسب_فيكتور": "langchain_astradb.vectorstores.AstraDBVectorStore.similarity_search_with_embedding_by_vector",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_شغّل_كويري": "langchain_astradb.vectorstores.AstraDBVectorStore.run_query",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_شغّل_كويري_راو": "langchain_astradb.vectorstores.AstraDBVectorStore.run_query_raw",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_صفّي_إلى_كويري": "langchain_astradb.vectorstores.AstraDBVectorStore.filter_to_query",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_فروم_تيكستس": "langchain_astradb.vectorstores.AstraDBVectorStore.from_texts",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_فروم_دوكومينتس": "langchain_astradb.vectorstores.AstraDBVectorStore.from_documents",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_فول_ديكود_استرا_دب_ريرانكيد_نتيجة": "langchain_astradb.vectorstores.AstraDBVectorStore.full_decode_astra_db_reranked_result",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_فول_ديكود_استرا_دب_فاوند_دوكومينت": "langchain_astradb.vectorstores.AstraDBVectorStore.full_decode_astra_db_found_document",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_فيكتور_ستور_ميتاداتا_سيرتش": "langchain_astradb.vectorstores.AstraDBVectorStore.metadata_search",
    "لانجتشين_استرادب_فيكتورستوريس_استرا_DB_كويري_نتيجة": "langchain_astradb.vectorstores.AstraDBQueryResult",
    "لانجتشين_استرادب_فيكتورستوريس_هيبريد_حد_عامل_بريسكريبتيون": "langchain_astradb.vectorstores.HybridLimitFactorPrescription",
    "لانجتشين_استرادب_وتيلس_استرادب_استرا_DB_خطأ": "langchain_astradb.utils.astradb.AstraDBError",
    "لانجتشين_استرادب_وتيلس_استرادب_سيتوب_نمط": "langchain_astradb.utils.astradb.SetupMode",
    "لانجتشين_استرادب_وتيلس_استرادب_هيبريد_سيرتش_نمط": "langchain_astradb.utils.astradb.HybridSearchMode",
}

LANGCHAIN_ASTRADB_CONSTS = {
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_TYPE_تشيكينج": "langchain_astradb.chat_message_histories.TYPE_CHECKING",
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_افتراضي_كوليكتيون_NAME": "langchain_astradb.chat_message_histories.DEFAULT_COLLECTION_NAME",
    "لانجتشين_استرادب_تشات_ميساج_هيستوريس_كومبونينت_NAME_تشاتميساجيهيستوري": "langchain_astradb.chat_message_histories.COMPONENT_NAME_CHATMESSAGEHISTORY",
    "لانجتشين_استرادب_دوكومينت_لوديرس_TYPE_تشيكينج": "langchain_astradb.document_loaders.TYPE_CHECKING",
    "لانجتشين_استرادب_دوكومينت_لوديرس_كومبونينت_NAME_لودير": "langchain_astradb.document_loaders.COMPONENT_NAME_LOADER",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_ASTRA_DB_CACHE_افتراضي_كوليكتيون_NAME": "langchain_astradb.cache.ASTRA_DB_CACHE_DEFAULT_COLLECTION_NAME",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_ASTRA_DB_سيمانتيك_CACHE_افتراضي_ثريشولد": "langchain_astradb.cache.ASTRA_DB_SEMANTIC_CACHE_DEFAULT_THRESHOLD",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_ASTRA_DB_سيمانتيك_CACHE_افتراضي_كوليكتيون_NAME": "langchain_astradb.cache.ASTRA_DB_SEMANTIC_CACHE_DEFAULT_COLLECTION_NAME",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_ASTRA_DB_سيمانتيك_CACHE_يمبيدينج_CACHE_SIZE": "langchain_astradb.cache.ASTRA_DB_SEMANTIC_CACHE_EMBEDDING_CACHE_SIZE",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_TYPE_تشيكينج": "langchain_astradb.cache.TYPE_CHECKING",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_كومبونينت_NAME_CACHE": "langchain_astradb.cache.COMPONENT_NAME_CACHE",
    "لانجتشين_استرادب_ذاكرة_مؤقتة_كومبونينت_NAME_سيمانتيكاتش": "langchain_astradb.cache.COMPONENT_NAME_SEMANTICCACHE",
    "لانجتشين_استرادب_ستوراج_MAX_كونكورينت_دوكومينت_ريبلاسيمينتس": "langchain_astradb.storage.MAX_CONCURRENT_DOCUMENT_REPLACEMENTS",
    "لانجتشين_استرادب_ستوراج_MAX_كونكورينت_دوكومينت_ينسيرتيونس": "langchain_astradb.storage.MAX_CONCURRENT_DOCUMENT_INSERTIONS",
    "لانجتشين_استرادب_ستوراج_TYPE_تشيكينج": "langchain_astradb.storage.TYPE_CHECKING",
    "لانجتشين_استرادب_ستوراج_كومبونينت_NAME_STORE": "langchain_astradb.storage.COMPONENT_NAME_STORE",
    "لانجتشين_استرادب_ستوراج_كومبونينت_NAME_بيتيستور": "langchain_astradb.storage.COMPONENT_NAME_BYTESTORE",
    "لانجتشين_استرادب_فيكتورستوريس_ERROR_ليكسيكال_QUERY_ON_نونهيبريد_سيرتش": "langchain_astradb.vectorstores.ERROR_LEXICAL_QUERY_ON_NONHYBRID_SEARCH",
    "لانجتشين_استرادب_فيكتورستوريس_MAX_SHOWN_ينسيرتيون_يرورس": "langchain_astradb.vectorstores.MAX_SHOWN_INSERTION_ERRORS",
    "لانجتشين_استرادب_فيكتورستوريس_MAX_كونكورينت_GET_BY_IDS_ريكويستس": "langchain_astradb.vectorstores.MAX_CONCURRENT_GET_BY_IDS_REQUESTS",
    "لانجتشين_استرادب_فيكتورستوريس_MAX_كونكورينت_دوكومينت_ديليتيونس": "langchain_astradb.vectorstores.MAX_CONCURRENT_DOCUMENT_DELETIONS",
    "لانجتشين_استرادب_فيكتورستوريس_MAX_كونكورينت_دوكومينت_ريبلاسيمينتس": "langchain_astradb.vectorstores.MAX_CONCURRENT_DOCUMENT_REPLACEMENTS",
    "لانجتشين_استرادب_فيكتورستوريس_MAX_كونكورينت_دوكومينت_ينسيرتيونس": "langchain_astradb.vectorstores.MAX_CONCURRENT_DOCUMENT_INSERTIONS",
    "لانجتشين_استرادب_فيكتورستوريس_TYPE_تشيكينج": "langchain_astradb.vectorstores.TYPE_CHECKING",
    "لانجتشين_استرادب_فيكتورستوريس_افتراضي_ID_LIST_SIZE": "langchain_astradb.vectorstores.DEFAULT_ID_LIST_SIZE",
    "لانجتشين_استرادب_فيكتورستوريس_دوكومينت_الريدي_يكسيستس_API_ERROR_CODE": "langchain_astradb.vectorstores.DOCUMENT_ALREADY_EXISTS_API_ERROR_CODE",
    "لانجتشين_استرادب_فيكتورستوريس_ريرانك_SCORE_KEY": "langchain_astradb.vectorstores.RERANK_SCORE_KEY",
    "لانجتشين_استرادب_فيكتورستوريس_فيكتور_FIELD_NAME": "langchain_astradb.vectorstores.VECTOR_FIELD_NAME",
    "لانجتشين_استرادب_فيكتورستوريس_فيكتوريز_FIELD_NAME": "langchain_astradb.vectorstores.VECTORIZE_FIELD_NAME",
    "لانجتشين_استرادب_فيكتورستوريس_كومبونينت_NAME_فيكتورستور": "langchain_astradb.vectorstores.COMPONENT_NAME_VECTORSTORE",
    "لانجتشين_استرادب_فيكتورستوريس_ليكسيكال_FIELD_NAME": "langchain_astradb.vectorstores.LEXICAL_FIELD_NAME",
    "لانجتشين_استرادب_فيكتورستوريس_وارنينج_هيبريد_سيرتش_WITH_سكوريس": "langchain_astradb.vectorstores.WARNING_HYBRID_SEARCH_WITH_SCORES",
    "لانجتشين_استرادب_وتيلس_استرادب_API_يندبوينت_ENV_VAR": "langchain_astradb.utils.astradb.API_ENDPOINT_ENV_VAR",
    "لانجتشين_استرادب_وتيلس_استرادب_ASTRA_DB_ريكويست_مهلة_MS": "langchain_astradb.utils.astradb.ASTRA_DB_REQUEST_TIMEOUT_MS",
    "لانجتشين_استرادب_وتيلس_استرادب_LC_CORE_كالير_NAME": "langchain_astradb.utils.astradb.LC_CORE_CALLER_NAME",
    "لانجتشين_استرادب_وتيلس_استرادب_LC_CORE_كالير_فيرسيون": "langchain_astradb.utils.astradb.LC_CORE_CALLER_VERSION",
    "لانجتشين_استرادب_وتيلس_استرادب_LC_استرادب_فيرسيون": "langchain_astradb.utils.astradb.LC_ASTRADB_VERSION",
    "لانجتشين_استرادب_وتيلس_استرادب_MAX_كونكورينت_GET_BY_IDS_ريكويستس": "langchain_astradb.utils.astradb.MAX_CONCURRENT_GET_BY_IDS_REQUESTS",
    "لانجتشين_استرادب_وتيلس_استرادب_MAX_كونكورينت_دوكومينت_ديليتيونس": "langchain_astradb.utils.astradb.MAX_CONCURRENT_DOCUMENT_DELETIONS",
    "لانجتشين_استرادب_وتيلس_استرادب_MAX_كونكورينت_دوكومينت_ريبلاسيمينتس": "langchain_astradb.utils.astradb.MAX_CONCURRENT_DOCUMENT_REPLACEMENTS",
    "لانجتشين_استرادب_وتيلس_استرادب_MAX_كونكورينت_دوكومينت_ينسيرتيونس": "langchain_astradb.utils.astradb.MAX_CONCURRENT_DOCUMENT_INSERTIONS",
    "لانجتشين_استرادب_وتيلس_استرادب_TOKEN_ENV_VAR": "langchain_astradb.utils.astradb.TOKEN_ENV_VAR",
    "لانجتشين_استرادب_وتيلس_استرادب_TYPE_تشيكينج": "langchain_astradb.utils.astradb.TYPE_CHECKING",
    "لانجتشين_استرادب_وتيلس_استرادب_افتراضي_ID_LIST_SIZE": "langchain_astradb.utils.astradb.DEFAULT_ID_LIST_SIZE",
    "لانجتشين_استرادب_وتيلس_استرادب_سورفي_رقم_OF_دوكومينتس": "langchain_astradb.utils.astradb.SURVEY_NUMBER_OF_DOCUMENTS",
    "لانجتشين_استرادب_وتيلس_استرادب_كوليكتيون_ديفاولتس_ميسماتش_ERROR_ميساج": "langchain_astradb.utils.astradb.COLLECTION_DEFAULTS_MISMATCH_ERROR_MESSAGE",
    "لانجتشين_استرادب_وتيلس_استرادب_كومبونينت_NAME_CACHE": "langchain_astradb.utils.astradb.COMPONENT_NAME_CACHE",
    "لانجتشين_استرادب_وتيلس_استرادب_كومبونينت_NAME_STORE": "langchain_astradb.utils.astradb.COMPONENT_NAME_STORE",
    "لانجتشين_استرادب_وتيلس_استرادب_كومبونينت_NAME_بيتيستور": "langchain_astradb.utils.astradb.COMPONENT_NAME_BYTESTORE",
    "لانجتشين_استرادب_وتيلس_استرادب_كومبونينت_NAME_تشاتميساجيهيستوري": "langchain_astradb.utils.astradb.COMPONENT_NAME_CHATMESSAGEHISTORY",
    "لانجتشين_استرادب_وتيلس_استرادب_كومبونينت_NAME_سيمانتيكاتش": "langchain_astradb.utils.astradb.COMPONENT_NAME_SEMANTICCACHE",
    "لانجتشين_استرادب_وتيلس_استرادب_كومبونينت_NAME_فيكتورستور": "langchain_astradb.utils.astradb.COMPONENT_NAME_VECTORSTORE",
    "لانجتشين_استرادب_وتيلس_استرادب_كومبونينت_NAME_لودير": "langchain_astradb.utils.astradb.COMPONENT_NAME_LOADER",
    "لانجتشين_استرادب_وتيلس_استرادب_كيسباك_ENV_VAR": "langchain_astradb.utils.astradb.KEYSPACE_ENV_VAR",
    "لانجتشين_استرادب_وتيلس_استرادب_يكسيستينج_كوليكتيون_ERROR_CODE": "langchain_astradb.utils.astradb.EXISTING_COLLECTION_ERROR_CODE",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_اوتوديتيكت_ليكسيكال_FIELD_NAME": "langchain_astradb.utils.vector_store_autodetect.LEXICAL_FIELD_NAME",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_NO_NULL_فيكتور_MSG": "langchain_astradb.utils.vector_store_codecs.NO_NULL_VECTOR_MSG",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_TYPE_تشيكينج": "langchain_astradb.utils.vector_store_codecs.TYPE_CHECKING",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_افتراضي_ميتاداتا_FIELD_NAME": "langchain_astradb.utils.vector_store_codecs.DEFAULT_METADATA_FIELD_NAME",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_ريرانك_SORT_TOP_FIELD_NAME": "langchain_astradb.utils.vector_store_codecs.RERANK_SORT_TOP_FIELD_NAME",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_سطّح_كونفليكت_MSG": "langchain_astradb.utils.vector_store_codecs.FLATTEN_CONFLICT_MSG",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_سيميلاريتي_FIELD_NAME": "langchain_astradb.utils.vector_store_codecs.SIMILARITY_FIELD_NAME",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_فيكتور_FIELD_NAME": "langchain_astradb.utils.vector_store_codecs.VECTOR_FIELD_NAME",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_فيكتور_ريكويريد_بريمبل_MSG": "langchain_astradb.utils.vector_store_codecs.VECTOR_REQUIRED_PREAMBLE_MSG",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_فيكتوريز_FIELD_NAME": "langchain_astradb.utils.vector_store_codecs.VECTORIZE_FIELD_NAME",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_فيكتوريز_NOT_افيلابل_MSG": "langchain_astradb.utils.vector_store_codecs.VECTORIZE_NOT_AVAILABLE_MSG",
    "لانجتشين_استرادب_وتيلس_فيكتور_ستور_كوديكس_ليكسيكال_FIELD_NAME": "langchain_astradb.utils.vector_store_codecs.LEXICAL_FIELD_NAME",
}

IMPORT_MODULES = ['langchain_astradb', 'langchain_astradb.cache', 'langchain_astradb.chat_message_histories', 'langchain_astradb.document_loaders', 'langchain_astradb.storage', 'langchain_astradb.utils.astradb', 'langchain_astradb.utils.vector_store_autodetect', 'langchain_astradb.utils.vector_store_codecs', 'langchain_astradb.vectorstores']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_astradb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_ASTRADB_HELP = [
    "# langchain_astradb - مكتبة langchain_astradb للغة APL",
]

_LANGCHAIN_ASTRADB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_astradb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_ASTRADB_CONSTS:
        return LANGCHAIN_ASTRADB_CONSTS[word]
    if word in LANGCHAIN_ASTRADB_FUNCS:
        return LANGCHAIN_ASTRADB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_ASTRADB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_ASTRADB_TOKEN.sub(_langchain_astradb_replace, text)
